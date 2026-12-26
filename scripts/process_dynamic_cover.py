#!/usr/bin/env python3
"""Convert AI videos (or generate local shimmer loops) into WeChat-compliant 960x1280 3s dynamic red packet covers."""

import argparse
import math
import os
import subprocess
import tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps


W, H = 960, 1280
FPS = 30


def probe_video(path: str) -> dict:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration,size,bit_rate:stream=codec_type,codec_name,pix_fmt,width,height,r_frame_rate",
        "-of",
        "default=noprint_wrappers=1",
        path,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    info = {}
    for line in res.stdout.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            info[k.strip()] = v.strip()
    return info


def build_reframe_assets(input_video: str, work_dir: str, scale_ratio: float, shift_y: int) -> tuple[str, str, int, int, int, int]:
    """Build seamless top-extended background and feathered alpha mask to push hero down below WeChat header text."""
    f0_path = os.path.join(work_dir, "f0.png")
    subprocess.run(
        ["ffmpeg", "-y", "-i", input_video, "-vf", f"scale={W}:{H}:flags=lanczos", "-frames:v", "1", f0_path],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    f0 = Image.open(f0_path).convert("RGB")
    top_strip = f0.crop((0, 0, W, 320))
    arr_f0 = np.asarray(f0, dtype=np.float32)
    edge_col = (arr_f0[:, :28, :].mean(axis=1) + arr_f0[:, -28:, :].mean(axis=1)) / 2.0
    kernel = np.ones(41, dtype=np.float32) / 41.0
    smooth_col = np.zeros_like(edge_col)
    for c in range(3):
        smooth_col[:, c] = np.convolve(np.pad(edge_col[:, c], 20, mode="edge"), kernel, mode="valid")
    bg_arr = np.broadcast_to(smooth_col[:, None, :], (H, W, 3)).copy()
    top_arr = np.asarray(top_strip, dtype=np.float32)
    alpha_t = np.ones((320, 1, 1), dtype=np.float32)
    alpha_t[200:320, 0, 0] = np.linspace(1.0, 0.0, 120)
    bg_arr[:320] = top_arr * alpha_t + bg_arr[:320] * (1.0 - alpha_t)
    bg_path = os.path.join(work_dir, "bg_960x1280.png")
    Image.fromarray(np.clip(bg_arr, 0, 255).astype(np.uint8)).save(bg_path)

    sw = int(round(W * scale_ratio)) // 2 * 2
    sh = int(round(H * scale_ratio)) // 2 * 2
    ox = (W - sw) // 2
    oy = min(H - sh, max(0, shift_y))

    mask = np.ones((sh, sw), dtype=np.float32)
    fy = np.linspace(0.0, 1.0, min(72, sh // 4))[:, None]
    mask[: fy.shape[0], :] *= fy
    fx = np.linspace(0.0, 1.0, min(44, sw // 6))[None, :]
    mask[:, : fx.shape[1]] *= fx
    mask[:, -fx.shape[1] :] *= fx[:, ::-1]
    mask = 0.5 - 0.5 * np.cos(np.pi * mask)
    mask_path = os.path.join(work_dir, "fg_mask.png")
    Image.fromarray((mask * 255).astype(np.uint8), mode="L").save(mask_path)
    return bg_path, mask_path, sw, sh, ox, oy


def convert_ai_video(
    input_video: str,
    out_dir: str,
    prefix: str,
    duration: float = 3.0,
    highlight_start: float = 0.75,
    reframe_scale: float = 1.0,
    shift_y: int = 0,
) -> None:
    os.makedirs(out_dir, exist_ok=True)
    src_info = probe_video(input_video)
    src_dur = float(src_info.get("duration", 4.0))
    print(f"[INFO] Source: {src_info.get('width')}x{src_info.get('height')}, {src_dur:.3f}s, {src_info.get('r_frame_rate')} fps")

    out_loop = os.path.join(out_dir, f"{prefix}_完整循环_960x1280_3s.mp4")
    out_cut = os.path.join(out_dir, f"{prefix}_原速高光_960x1280_3s.mp4")
    out_static = os.path.join(out_dir, f"{prefix}_配套静态封面_957x1278.jpg")

    with tempfile.TemporaryDirectory() as td:
        use_reframe = reframe_scale < 0.995 or shift_y > 0
        if use_reframe:
            bg_path, mask_path, sw, sh, ox, oy = build_reframe_assets(input_video, td, reframe_scale, shift_y)

        def run_encode(dst_mp4: str, speed_ratio: float | None = None, ss: float | None = None) -> None:
            if use_reframe:
                vid_chain = f"scale={sw}:{sh}:flags=lanczos,fps={FPS}"
                if speed_ratio:
                    vid_chain = f"setpts=PTS*{speed_ratio:.6f},{vid_chain}"
                fc = (
                    f"[1:v]{vid_chain},format=rgba[fg];"
                    f"[2:v]format=gray[m];"
                    f"[fg][m]alphamerge[fga];"
                    f"[0:v][fga]overlay={ox}:{oy}:shortest=1,format=yuv420p[out]"
                )
                cmd = ["ffmpeg", "-y", "-loop", "1", "-r", str(FPS), "-i", bg_path]
                if ss is not None:
                    cmd += ["-ss", f"{ss:.3f}", "-t", f"{duration:.3f}"]
                cmd += ["-i", input_video, "-loop", "1", "-r", str(FPS), "-i", mask_path]
                cmd += ["-filter_complex", fc, "-map", "[out]"]
            else:
                vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
                if speed_ratio:
                    vf = f"setpts=PTS*{speed_ratio:.6f},{vf}"
                cmd = ["ffmpeg", "-y"]
                if ss is not None:
                    cmd += ["-ss", f"{ss:.3f}", "-t", f"{duration:.3f}"]
                cmd += ["-i", input_video, "-vf", vf]

            cmd += [
                "-an",
                "-t",
                f"{duration:.3f}",
                "-c:v",
                "libx264",
                "-profile:v",
                "high",
                "-level",
                "4.0",
                "-pix_fmt",
                "yuv420p",
                "-b:v",
                "2300k",
                "-maxrate",
                "2700k",
                "-bufsize",
                "4000k",
                "-movflags",
                "+faststart",
                dst_mp4,
            ]
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # 1) Full loop smoothly retimed to target duration
        run_encode(out_loop, speed_ratio=(duration / src_dur) if src_dur > duration else None)
        # 2) Original-speed highlight cut
        ss_eff = min(highlight_start, max(0.0, src_dur - duration))
        run_encode(out_cut, ss=ss_eff)

        # 3) Pixel-aligned matching static cover from frame 0 of out_loop
        tmp_f0 = os.path.join(td, "aligned_f0.png")
        subprocess.run(
            ["ffmpeg", "-y", "-i", out_loop, "-frames:v", "1", tmp_f0],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        im_f0 = ImageOps.fit(Image.open(tmp_f0).convert("RGB"), (957, 1278), method=Image.Resampling.LANCZOS)
        im_f0.save(out_static, format="JPEG", quality=94, optimize=True, progressive=True)

    for p in (out_loop, out_cut):
        inf = probe_video(p)
        print(
            f"[OK] {os.path.basename(p)} | {inf.get('width')}x{inf.get('height')} | "
            f"{float(inf.get('duration', 0)):.2f}s | {inf.get('codec_name')}/{inf.get('pix_fmt')} | "
            f"{int(inf.get('bit_rate', 0)) / 1000:.0f} kbps | {os.path.getsize(p) / (1024 * 1024):.2f} MB"
        )
    print(f"[OK] Matching Static Cover: {os.path.basename(out_static)} | 957x1278 | {os.path.getsize(out_static) / 1024:.1f} KB")


def generate_shimmer_loop(input_image: str, output_mp4: str, duration: float = 3.0) -> None:
    """Create a 3.0s seamless-loop metallic shimmer & golden stardust WeChat dynamic cover from a static image."""
    os.makedirs(os.path.dirname(os.path.abspath(output_mp4)), exist_ok=True)
    im = ImageOps.fit(Image.open(input_image).convert("RGB"), (W, H), method=Image.Resampling.LANCZOS)
    base = np.asarray(im, dtype=np.float32)
    r, g, b = base[:, :, 0], base[:, :, 1], base[:, :, 2]
    gold = np.clip((r - 140) / 115.0, 0, 1) * np.clip((g - 100) / 110.0, 0, 1) * np.clip((g - b - 18) / 60.0, 0, 1)
    gold_mask = np.asarray(Image.fromarray((gold * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4)), dtype=np.float32) / 255.0

    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = xx / W, yy / H
    diag = nx * 0.72 + ny * 0.48
    ui_calm = np.clip((ny - 0.16) / 0.14, 0.12, 1.0)
    rng = np.random.default_rng(42)
    n_dust = 42
    dx = rng.uniform(0.06, 0.94, n_dust)
    dy0 = rng.uniform(0.24, 0.86, n_dust)
    dr = rng.uniform(3.0, 9.0, n_dust)
    dph = rng.uniform(0, 2 * math.pi, n_dust)
    ddy = rng.uniform(0.06, 0.14, n_dust)
    dsw = rng.uniform(0.008, 0.022, n_dust)

    n_frames = int(round(FPS * duration))
    cmd = [
        "ffmpeg", "-y", "-f", "rawvideo", "-vcodec", "rawvideo",
        "-s", f"{W}x{H}", "-pix_fmt", "rgb24", "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-profile:v", "high", "-level", "4.0",
        "-pix_fmt", "yuv420p", "-b:v", "2200k", "-maxrate", "2600k", "-bufsize", "4000k",
        "-movflags", "+faststart", output_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    for f in range(n_frames):
        t = f / float(n_frames)
        ang = 2.0 * math.pi * t
        zoom = 1.0 + 0.007 * (1.0 - math.cos(ang))
        if zoom > 1.0001:
            cw, ch = W / zoom, H / zoom
            x0 = max(0.0, min(W - cw, W * 0.5 - cw / 2.0))
            y0 = max(0.0, min(H - ch, H * 0.56 - ch / 2.0))
            frame = np.asarray(im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BILINEAR), dtype=np.float32)
        else:
            frame = base.copy()

        add = np.zeros((H, W, 3), dtype=np.float32)
        sweep = -0.25 + 1.70 * t
        band = np.exp(-((diag - sweep) / 0.095) ** 2) * gold_mask * ui_calm * 56.0
        add[:, :, 0] += band
        add[:, :, 1] += band * 0.90
        add[:, :, 2] += band * 0.55

        for i in range(n_dust):
            lt = (t + dph[i] / (2 * math.pi)) % 1.0
            al = (math.sin(math.pi * lt) ** 1.5) * 0.55
            px = (dx[i] + math.sin(ang + dph[i]) * dsw[i]) * W
            py = (dy0[i] - lt * ddy[i]) * H
            if 0.20 * W < px < 0.80 * W and py < 0.26 * H:
                al *= 0.20
            rad = dr[i]
            ri = int(math.ceil(rad * 2.5))
            x0i, x1i = max(0, int(px) - ri), min(W, int(px) + ri + 1)
            y0i, y1i = max(0, int(py) - ri), min(H, int(py) + ri + 1)
            if x1i > x0i and y1i > y0i:
                gy, gx = np.mgrid[y0i:y1i, x0i:x1i].astype(np.float32)
                val = np.exp(-(((gx - px) / rad) ** 2 + ((gy - py) / rad) ** 2) * 1.6) * al
                add[y0i:y1i, x0i:x1i, 0] += val * 255.0
                add[y0i:y1i, x0i:x1i, 1] += val * 224.0
                add[y0i:y1i, x0i:x1i, 2] += val * 130.0

        proc.stdin.write(np.clip(frame + add, 0, 255).astype(np.uint8).tobytes())

    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="ignore")
    if proc.wait() != 0:
        raise RuntimeError(f"FFmpeg failed: {err[-400:]}")
    inf = probe_video(output_mp4)
    print(f"[OK] Shimmer Cover: {output_mp4} | {inf.get('width')}x{inf.get('height')} | {os.path.getsize(output_mp4) / (1024 * 1024):.2f} MB")


def main() -> None:
    parser = argparse.ArgumentParser(description="WeChat dynamic red packet cover processor (960x1280 H.264 3s).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cv = sub.add_parser("convert", help="Convert AI video to compliant 3s MP4s + aligned static cover.")
    p_cv.add_argument("--input", required=True)
    p_cv.add_argument("--out-dir", required=True)
    p_cv.add_argument("--prefix", default="03_动态封面")
    p_cv.add_argument("--duration", type=float, default=3.0)
    p_cv.add_argument("--highlight-start", type=float, default=0.75)
    p_cv.add_argument("--reframe-scale", type=float, default=1.0, help="e.g. 0.90 to clear WeChat top blessing text.")
    p_cv.add_argument("--shift-y", type=int, default=0, help="e.g. 128 when reframe-scale=0.90.")

    p_sh = sub.add_parser("shimmer", help="Generate 3s seamless shimmer loop MP4 directly from a static cover.")
    p_sh.add_argument("--input", required=True)
    p_sh.add_argument("--output", required=True)
    p_sh.add_argument("--duration", type=float, default=3.0)

    args = parser.parse_args()
    if args.cmd == "convert":
        convert_ai_video(
            args.input, args.out_dir, args.prefix, args.duration, args.highlight_start, args.reframe_scale, args.shift_y
        )
    elif args.cmd == "shimmer":
        generate_shimmer_loop(args.input, args.output, args.duration)


if __name__ == "__main__":
    main()
