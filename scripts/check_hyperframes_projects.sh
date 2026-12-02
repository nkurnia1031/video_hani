#!/usr/bin/env bash
set -uo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
run_id="${GITHUB_RUN_ID:-local-$$}"
results_dir="${RUNNER_TEMP:-${TMPDIR:-/tmp}}/hyperframes-check-results-${run_id}"
mkdir -p "$results_dir"

projects=$(cat <<'PROJECTS'
00|storyboard/hyperframes/scene-00|0.6,1.5,2.5,3.85
01|storyboard/hyperframes/scene-01|0,3,8,13,18,23,28.5
02|storyboard/hyperframes|0,4,9,15,19,25,29.5,34.5
03|storyboard/hyperframes/scene-03|0,7,14,15,17.15,17.35,17.77,18.02,18.57,20.9,22,24.15,27.3,29,29.5,30,37,44,45,48,49.5
04|storyboard/hyperframes/scene-04|0,6,11.5,12,12.58,12.82,13.22,13.76,14.42,15.1,16.5,17,17.45,17.66,17.92,18,19,21.5,22,22.42,22.94,23.2,24.7,25.25,25.82,27,31.5,32,32.6,33.25,34,34.58,36,36.2,39.5
05|storyboard/hyperframes/scene-05|0,1.5,5.8,6.2,14,25,38,44.5
06|storyboard/hyperframes/scene-06|0,1.35,1.57,1.9,2.02,2.4,2.5,2.9,4,6.1,6.4,6.6,6.9,7.1,7.3,9.5,10.5,11.28,11.44,11.6,12.3,12.45,12.6,13.05,13.17,13.29,13.82,13.94,14.06,14.5,15.35,15.64,15.85,16.12,16.23,16.34,16.37,16.62,16.78,16.82,16.94,17.06,17.54,17.7,17.86,18.45,18.76,19.07,19.8,20.5,22.75,22.94,23.37,23.56,23.99,24.18,24.61,24.8,25.25,27.25,29.5
07|storyboard/hyperframes/scene-07|0,1.5,4.5,5.8,6.2,9.5
full-film|storyboard/hyperframes/full-film|2.5,4.5,7.4,24,33.5,48,68.5,84,119.8,134,160.8,181.8,184,206.4,221,230.1,234,235.5,259.5,269,270.8,274.5,275.026
PROJECTS
)

failed=0
while IFS='|' read -r scene project snapshots; do
  [[ -n "$scene" ]] || continue
  check_log="$results_dir/${scene}-check.log"
  snapshot_log="$results_dir/${scene}-snapshot.log"
  printf '\n=== Scene %s: %s ===\n' "$scene" "$project"

  if (cd "$repo_root/$project" && hyperframes check --json >"$check_log" 2>&1); then
    printf 'check: PASS\n'
  else
    printf 'check: FAIL (see %s)\n' "$check_log"
    tail -n 80 "$check_log"
    failed=1
  fi

  if [[ "$scene" == "full-film" ]]; then
    if (cd "$repo_root/$project" && hyperframes snapshot --at "$snapshots" >"$snapshot_log" 2>&1); then
      printf 'full-film snapshots: PASS\n'
    else
      printf 'full-film snapshots: FAIL (see %s)\n' "$snapshot_log"
      tail -n 80 "$snapshot_log"
      failed=1
    fi
  else
    printf 'snapshots: skipped; visual review uses the combined full-film project\n'
  fi

  source_artifacts="$repo_root/$project/.hyperframes/artifacts"
  if [[ -d "$source_artifacts" ]]; then
    mkdir -p "$results_dir/$scene"
    cp -R "$source_artifacts/." "$results_dir/$scene/"
  fi
done <<< "$projects"

exit "$failed"
