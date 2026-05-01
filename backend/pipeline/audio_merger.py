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
    except:
        return 60.0


def merge_audio_video(video_path: str, narration_audio_path: str, output_path: str) -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    duration = get_video_duration(video_path)
    print(f"[Audio Merger] Video duration: {duration:.2f}s")

    # Check if video has original audio track
    probe_cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "a",
        "-show_entries", "stream=codec_type",
        "-of", "default=noprint_wrappers=1:nokey=1",
        video_path
    ]
    probe_result = subprocess.run(probe_cmd, capture_output=True, text=True)
    has_audio = "audio" in probe_result.stdout.strip()

    if has_audio:
        # Mix original audio (low volume) + narration
        cmd = [
            "ffmpeg", "-y",
            "-i", video_path,
            "-i", narration_audio_path,
            "-filter_complex",
            "[0:a]volume=0.2[a1];[1:a]volume=1.0[a2];[a1][a2]amix=inputs=2:duration=first[aout]",
            "-map", "0:v:0",
            "-map", "[aout]",
            "-c:v", "copy",
            "-c:a", "aac",
            "-b:a", "192k",
            "-t", str(duration),
            output_path
        ]
    else:
        # No original audio — just add narration, trim to video length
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

    print(f"[Audio Merger] Running FFmpeg command...")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode == 0:
        print(f"[Audio Merger] Success: {output_path}")
        return output_path

    print(f"[Audio Merger] FFmpeg stderr: {result.stderr[-500:]}")
    
    # Fallback: try simpler merge without mixing
    fallback_cmd = [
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
    fallback_result = subprocess.run(fallback_cmd, capture_output=True, text=True)

    if fallback_result.returncode == 0:
        print(f"[Audio Merger] Fallback success: {output_path}")
        return output_path

    print(f"[Audio Merger] Fallback stderr: {fallback_result.stderr[-500:]}")

    # Re-encode if copy merge fails
    cmd2 = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-i", narration_audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-t", str(duration),
        "-shortest",
        output_path
    ]
    result2 = subprocess.run(cmd2, capture_output=True, text=True)

    if result2.returncode != 0:
        print(f"[Audio Merger] Re-encode stderr: {result2.stderr[-500:]}")
        raise RuntimeError(f"FFmpeg failed: {result2.stderr[-300:]}")

    print(f"[Audio Merger] Re-encode success: {output_path}")
    return output_path
