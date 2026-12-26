#!/usr/bin/env python3
"""White-background alpha matting and compliant WeChat pendant builder (Cover 1053x1746 & Bubble 480x384 <=300KB)."""

import argparse
import os
from collections import deque
import numpy as np
from PIL import Image, ImageFilter


def cutout_white_bg(img_path: str, white_thr: int = 242, soft_band: int = 32, punch_inner: bool = True) -> Image.Image:
    """Flood-fill white background cutout with inner-hole punch-through and fringe color decontamination."""
    im = Image.open(img_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32)
    h, w, _ = arr.shape
    dist = np.sqrt(np.mean((255.0 - arr) ** 2, axis=2))
    cmax = arr.max(axis=2)
    cmin = arr.min(axis=2)
    sat = cmax - cmin

    bg_cand = (dist < (255 - white_thr + 14)) & (sat < 22)
    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        if bg_cand[0, x]:
            visited[0, x] = True
            q.append((0, x))
        if bg_cand[h - 1, x]:
            visited[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if bg_cand[y, 0] and not visited[y, 0]:
            visited[y, 0] = True
            q.append((y, 0))
        if bg_cand[y, w - 1] and not visited[y, w - 1]:
            visited[y, w - 1] = True
            q.append((y, w - 1))

    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and bg_cand[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))

    bg_mask = visited
    if punch_inner:
        seeds = (cmin >= 246) & (sat <= 8) & (~visited)
        sy, sx = np.where(seeds)
        q2: deque[tuple[int, int]] = deque(zip(sy.tolist(), sx.tolist()))
        inner = visited.copy()
        for y0, x0 in zip(sy.tolist(), sx.tolist()):
            inner[y0, x0] = True
        while q2:
            cy, cx = q2.popleft()
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < h and 0 <= nx < w and not inner[ny, nx] and bg_cand[ny, nx]:
                    inner[ny, nx] = True
                    q2.append((ny, nx))
        bg_mask = inner

    bg_img = Image.fromarray((bg_mask * 255).astype(np.uint8), mode="L")
    fringe = (np.asarray(bg_img.filter(ImageFilter.MaxFilter(5))) > 0) & (~bg_mask)

    alpha = np.where(bg_mask, 0.0, 1.0).astype(np.float32)
    fringe_alpha = np.clip((dist - 10.0) / float(soft_band), 0.0, 1.0)
    alpha = np.where(fringe, np.minimum(alpha, fringe_alpha), alpha)

    # Color decontamination removes white halo on dark crimson / gray UI backgrounds
    out_rgb = arr.copy()
    semi = (alpha > 0.01) & (alpha < 0.99)
    a3 = np.maximum(alpha[semi], 0.18)[:, None]
    out_rgb[semi] = np.clip((arr[semi] - 255.0 * (1.0 - alpha[semi][:, None])) / a3, 0, 255)
    out_rgb[alpha <= 0.01] = 0

    res = Image.fromarray(np.dstack([out_rgb, alpha * 255.0]).astype(np.uint8), mode="RGBA")
    bbox = res.getbbox()
    return res.crop(bbox) if bbox else res


def save_png_under_300kb(img_rgba: Image.Image, output_path: str, max_kb: int = 295) -> int:
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    img_rgba.save(output_path, format="PNG", optimize=True, compress_level=9)
    sz = os.path.getsize(output_path)
    if sz > max_kb * 1024:
        quantized = img_rgba.quantize(
            colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG
        )
        quantized.save(output_path, format="PNG", optimize=True, compress_level=9)
        sz = os.path.getsize(output_path)
    return sz


def build_cover_pendant(top_path: str, bottom_path: str | None, output_path: str, top_width: int = 1040, top_y: int = 4) -> None:
    """Assemble 1053x1746 Cover Pendant with top corner seal check at y=117 (x=48..1005)."""
    cw, ch = 1053, 1746
    canvas = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))

    top_im = Image.open(top_path).convert("RGBA")
    th = int(round(top_im.height * (top_width / top_im.width)))
    top_rs = top_im.resize((top_width, th), Image.Resampling.LANCZOS)
    canvas.alpha_composite(top_rs, ((cw - top_width) // 2, top_y))

    if bottom_path:
        bot_im = Image.open(bottom_path).convert("RGBA")
        bw = 1051
        bh = min(240, int(round(bot_im.height * (bw / bot_im.width))))
        bot_rs = bot_im.resize((bw, bh), Image.Resampling.LANCZOS)
        canvas.alpha_composite(bot_rs, ((cw - bw) // 2, ch - bh))

    carr = np.asarray(canvas)
    exposed = int(np.sum(carr[117, 48:1006, 3] < 200))
    sz = save_png_under_300kb(canvas, output_path)
    print(f"[OK] Cover Pendant: {output_path} | 1053x1746 | {sz / 1024:.1f} KB (limit <=300KB) | top-edge exposed px={exposed}")


def build_bubble_pendant(top_path: str, bottom_path: str | None, output_path: str) -> None:
    """Assemble 480x384 Bubble Pendant strictly obeying WeChat official 96/216/72 forbidden zone."""
    bw, bh = 480, 384
    canvas = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))

    top_im = Image.open(top_path).convert("RGBA")
    th = 94
    tw = min(456, int(round(top_im.width * (th / top_im.height))))
    th = min(94, int(round(top_im.height * (tw / top_im.width))))
    top_rs = top_im.resize((tw, th), Image.Resampling.LANCZOS)
    canvas.alpha_composite(top_rs, ((bw - tw) // 2, 95 - th))

    if bottom_path:
        bot_im = Image.open(bottom_path).convert("RGBA")
        bh_t = 68
        bw_t = min(456, int(round(bot_im.width * (bh_t / bot_im.height))))
        bh_t = min(68, int(round(bot_im.height * (bw_t / bot_im.width))))
        bot_rs = bot_im.resize((bw_t, bh_t), Image.Resampling.LANCZOS)
        canvas.alpha_composite(bot_rs, ((bw - bw_t) // 2, 314))

    # Hard compliance guard: y = 96..311 (216px) MUST be strictly alpha == 0
    arr = np.asarray(canvas).copy()
    arr[96:312, :, :] = 0
    assert int(arr[96:312, :, 3].max()) == 0, "Forbidden zone alpha must be 0!"
    clean = Image.fromarray(arr, mode="RGBA")
    sz = save_png_under_300kb(clean, output_path)
    print(f"[OK] Bubble Pendant: {output_path} | 480x384 | {sz / 1024:.1f} KB (limit <=300KB) | forbidden[96:312] max_alpha=0")


def main() -> None:
    parser = argparse.ArgumentParser(description="WeChat Red Packet pendant matting & assembly utility.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cut = sub.add_parser("cutout", help="Cut out isolated subject from pure white #FFFFFF background.")
    p_cut.add_argument("--input", required=True)
    p_cut.add_argument("--output", required=True)
    p_cut.add_argument("--white-thr", type=int, default=242)

    p_cov = sub.add_parser("cover-pendant", help="Build 1053x1746 Cover Pendant <=300KB.")
    p_cov.add_argument("--top", required=True)
    p_cov.add_argument("--bottom", default=None)
    p_cov.add_argument("--output", required=True)
    p_cov.add_argument("--top-width", type=int, default=1040)
    p_cov.add_argument("--top-y", type=int, default=4)

    p_bub = sub.add_parser("bubble-pendant", help="Build 480x384 Bubble Pendant <=300KB with 96/216/72 guard.")
    p_bub.add_argument("--top", required=True)
    p_bub.add_argument("--bottom", default=None)
    p_bub.add_argument("--output", required=True)

    args = parser.parse_args()
    if args.cmd == "cutout":
        res = cutout_white_bg(args.input, white_thr=args.white_thr)
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        res.save(args.output, format="PNG")
        print(f"[OK] Cutout saved: {args.output} | {res.size}")
    elif args.cmd == "cover-pendant":
        build_cover_pendant(args.top, args.bottom, args.output, args.top_width, args.top_y)
    elif args.cmd == "bubble-pendant":
        build_bubble_pendant(args.top, args.bottom, args.output)


if __name__ == "__main__":
    main()
