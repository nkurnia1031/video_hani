#!/usr/bin/env python3
"""Render the three Scene 2 Rive artboards and reuse the HyperFrames mix."""

from __future__ import annotations

import argparse
import os
import pty
import select
import shutil
import socket
import subprocess
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCENES = (("02a", 466), ("02b", 355), ("02c", 229))
FPS = 30
CAPTURE_SIZE = (720, 1308)
OUTPUT_SIZE = (720, 1280)


def run(cmd: list[str], **kwargs: object) -> None:
    subprocess.run(cmd, check=True, **kwargs)


def capture_frames(work: Path, rive: str) -> None:
    env = os.environ.copy()
    env.pop("EGL_PLATFORM", None)
    runtime_dir = work / "xdg-runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    runtime_dir.chmod(0o700)
    env["XDG_RUNTIME_DIR"] = str(runtime_dir)
    xvfb = shutil.which("Xvfb")
    if not xvfb:
        raise SystemExit("Xvfb is required for Rive's window renderer in this environment.")

    display_number = next(
        number for number in range(90, 200)
        if not Path(f"/tmp/.X{number}-lock").exists()
    )
    display = f":{display_number}"
    server = subprocess.Popen(
        [xvfb, display, "-screen", "0", "720x1308x24", "+extension", "GLX", "-ac"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    server_socket = Path(f"/tmp/.X11-unix/X{display_number}")
    try:
        for _ in range(200):
            if server.poll() is not None:
                raise SystemExit("Xvfb exited before its display became ready.")
            try:
                connection = socket.socket(socket.AF_UNIX)
                connection.connect(str(server_socket))
                connection.close()
                break
            except OSError:
                time.sleep(0.05)
        else:
            raise SystemExit("Timed out waiting for the Xvfb display.")

        env["DISPLAY"] = display
        from PIL import Image, ImageGrab

        def read_until(fd: int, pending: bytearray, token: bytes, log) -> None:
            deadline = time.monotonic() + 60
            while True:
                token_index = pending.find(token)
                if token_index >= 0:
                    del pending[:token_index + len(token)]
                    return
                if time.monotonic() >= deadline:
                    raise SystemExit(f"Timed out waiting for Rive CLI output: {token.decode(errors='replace')}")
                ready, _, _ = select.select([fd], [], [], 0.2)
                if not ready:
                    continue
                output = os.read(fd, 65536)
                if not output:
                    raise SystemExit("Rive CLI closed its command stream during capture.")
                log.write(output)
                log.flush()
                pending.extend(output)

        for scene, frame_count in SCENES:
            frame_dir = work / scene
            frame_dir.mkdir(parents=True, exist_ok=True)
            expected = [frame_dir / f"{frame:04d}.png" for frame in range(frame_count)]
            if all(path.is_file() for path in expected):
                valid = True
                for path in expected:
                    with Image.open(path) as image:
                        if image.size != OUTPUT_SIZE:
                            valid = False
                            break
                if valid:
                    continue
            for path in frame_dir.glob("*.png"):
                path.unlink()

            master_fd, slave_fd = pty.openpty()
            env["DISPLAY"] = display
            process = subprocess.Popen(
                [
                    rive,
                    str(ROOT / "storyboard" / "rive" / f"scene-{scene}"),
                    "--viewport=720x1280",
                    "--fit=contain",
                    "--window",
                    "--commands",
                ],
                stdin=slave_fd,
                stdout=slave_fd,
                stderr=slave_fd,
                env=env,
                close_fds=True,
            )
            os.close(slave_fd)
            pending = bytearray()
            log_path = work / f"{scene}.log"
            try:
                with log_path.open("wb") as log:
                    read_until(master_fd, pending, b"showing ", log)
                    os.write(master_fd, b"pause\n")
                    read_until(master_fd, pending, b"ok pause", log)
                    read_until(master_fd, pending, b"viewport 720x1280", log)

                    for frame, path in enumerate(expected):
                        if frame:
                            os.write(master_fd, b"advance 2\n")
                            read_until(master_fd, pending, b"ok advance", log)
                            time.sleep(0.05)
                        screenshot = ImageGrab.grab(xdisplay=display)
                        if screenshot.size != CAPTURE_SIZE:
                            raise SystemExit(f"Unexpected Rive window size for {scene}: {screenshot.size}")
                        screenshot.crop((0, 0, OUTPUT_SIZE[0], OUTPUT_SIZE[1])).save(path)
                        if frame and frame % 60 == 0:
                            print(f"Captured {scene}: {frame}/{frame_count} frames", flush=True)

                    os.write(master_fd, b"quit\n")
                    process.wait(timeout=10)
            finally:
                if process.poll() is None:
                    process.terminate()
                    process.wait(timeout=5)
                os.close(master_fd)
    finally:
        server.terminate()
        server.wait(timeout=5)


def input_frame(work: Path, global_frame: int) -> Path:
    offset = 0
    for scene, frame_count in SCENES:
        if global_frame < offset + frame_count:
            return work / scene / f"{global_frame - offset:04d}.png"
        offset += frame_count
    raise IndexError(global_frame)


def build_sequence(work: Path) -> Path:
    from PIL import Image

    sequence = work / "encode-sequence"
    if sequence.exists():
        shutil.rmtree(sequence)
    sequence.mkdir(parents=True, exist_ok=False)
    a_start, a_end = 451, 465
    b_start, b_end = 812, 820
    total_frames = sum(count for _, count in SCENES)
    for frame in range(total_frames):
        source = input_frame(work, frame)
        destination = sequence / f"{frame:04d}.png"
        if a_start <= frame <= a_end:
            color = (53, 30, 42)
            alpha = round(255 * (frame - a_start) / (a_end - a_start))
        elif b_start <= frame <= b_end:
            color = (248, 243, 234)
            alpha = round(255 * (frame - b_start) / (b_end - b_start))
        else:
            destination.symlink_to(source)
            continue
        with Image.open(source) as image:
            base = image.convert("RGBA")
        overlay = Image.new("RGBA", base.size, (*color, alpha))
        Image.alpha_composite(base, overlay).save(destination, optimize=True)
    return sequence


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work-dir", type=Path, default=Path("/tmp/video-hani-scene2-rive"))
    parser.add_argument("--hyperframes-mp4", type=Path, default=ROOT / "storyboard/hyperframes/rendered/scene-02-hyperframes.mp4")
    parser.add_argument("--output", type=Path, default=ROOT / "storyboard/previews/scene-02-rive.mp4")
    parser.add_argument("--capture-only", action="store_true", help="Capture Rive frames without muxing the HyperFrames audio yet.")
    parser.add_argument("--reuse-frames", action="store_true", help="Use captures already present in --work-dir.")
    args = parser.parse_args()

    work = args.work_dir.resolve()
    work.mkdir(parents=True, exist_ok=True)
    hframes_mp4 = args.hyperframes_mp4.resolve()
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    rive = shutil.which("rive") or "/root/.rive/bin/rive"
    ffmpeg = shutil.which("ffmpeg")
    if not Path(rive).is_file() or not ffmpeg:
        raise SystemExit("Rive CLI and ffmpeg must be installed.")
    if not hframes_mp4.is_file() and not args.capture_only:
        raise SystemExit(f"HyperFrames render with the shared audio mix is missing: {hframes_mp4}")

    if not args.reuse_frames:
        capture_frames(work, rive)
    if args.capture_only:
        print(f"Captured Rive frame sequences in {work}")
        return
    sequence = build_sequence(work)
    silent = work / "scene2-rive-silent.mp4"
    run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-framerate", str(FPS), "-start_number", "0", "-i", str(sequence / "%04d.png"),
        "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "18",
        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(silent),
    ])
    run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(silent), "-i", str(hframes_mp4),
        "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "copy",
        "-t", "35", "-movflags", "+faststart", str(output),
    ])
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
