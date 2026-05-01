import subprocess
import os


def get_video_duration(video_path: str) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        video_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return float(result.stdout.strip())
    except Exception:
        return 60.0


def merge_audio_video(video_path: str, narration_audio_path: str, output_path: str) -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    duration = get_video_duration(video_path)
    print(f"[Audio Merger] Video duration: {duration:.2f}s")

    # Simple merge — narration replaces/adds audio, trimmed to video length
    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-i", narration_audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-t", str(duration),
        output_path
    ]

    print(f"[Audio Merger] Running FFmpeg...")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode != 0:
        # Fallback: re-encode video too
        cmd2 = [
            "ffmpeg", "-y",
            "-i", video_path,
            "-i", narration_audio_path,
            "-map", "0:v:0",
            "-map", "1:a:0",
            "-c:v", "libx264",
            "-c:a", "aac",
            "-b:a", "192k",
            "-t", str(duration),
            output_path
        ]
        result2 = subprocess.run(cmd2, capture_output=True, text=True)
        if result2.returncode != 0:
            raise RuntimeError(f"FFmpeg failed: {result2.stderr[-300:]}")

    print(f"[Audio Merger] Success: {output_path}")
    return output_path
