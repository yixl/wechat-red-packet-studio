#!/usr/bin/env python3
"""True real-world WeChat Red Packet UI & Z-Order simulator (Open Packet Card + Chat Bubble)."""

import argparse
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont


def find_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    win_dir = r"C:\Windows\Fonts"
    candidates = [
        os.path.join(win_dir, "msyhbd.ttc" if bold else "msyh.ttc"),
        os.path.join(win_dir, "simhei.ttf"),
    ]
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_open_packet_real_zorder(
    cover_path: str, cover_pendant_path: str | None = None, sender: str = "小微的红包"
) -> Image.Image:
    """Render 1053x1746 Open Red Packet using REAL WeChat coordinates (Card x=48..1005, y=117..1708) & Z-Order."""
    cw, ch = 1053, 1746
    sim = Image.new("RGBA", (cw, ch), (247, 247, 247, 255))
    pend = Image.open(cover_pendant_path).convert("RGBA") if cover_pendant_path else None

    # Real Z-Order Layer 1: Bottom pendant sits BEHIND WeChat coral-red bottom body!
    if pend is not None:
        bot_only = pend.copy()
        ImageDraw.Draw(bot_only).rectangle([0, 0, cw, 1200], fill=(0, 0, 0, 0))
        sim = Image.alpha_composite(sim, bot_only)

    # Real Z-Order Layer 2: Red Packet Card (957x1591 at x=48, y=117)
    card = Image.new("RGBA", (957, 1591), (243, 85, 66, 255))
    cov = Image.open(cover_path).convert("RGBA").resize((957, 1278), Image.Resampling.LANCZOS)
    card.paste(cov, (0, 0))
    pts = [(x, int(1270 - 95 * (((x - 478.5) / 478.5) ** 2))) for x in range(0, 958, 6)]
    flap = Image.new("RGBA", (957, 1591), (0, 0, 0, 0))
    ImageDraw.Draw(flap).polygon(pts + [(957, 1591), (0, 1591)], fill=(243, 85, 66, 255))
    card = Image.alpha_composite(card, flap)

    cd = ImageDraw.Draw(card)
    gold_txt = (247, 224, 178, 255)
    f_n = find_font(42, bold=True)
    f_b = find_font(56, bold=False)
    f_k = find_font(92, bold=True)

    nb = cd.textbbox((0, 0), sender, font=f_n)
    cd.text(((957 - (nb[2] - nb[0])) // 2, 220), sender, font=f_n, fill=gold_txt)
    bless = "恭喜发财，大吉大利"
    bb = cd.textbbox((0, 0), bless, font=f_b)
    cd.text(((957 - (bb[2] - bb[0])) // 2, 315), bless, font=f_b, fill=gold_txt)

    kx, ky, kr = 478, 1275, 118
    cd.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=(235, 205, 154, 255))
    kb = cd.textbbox((0, 0), "開", font=f_k)
    cd.text((kx - (kb[2] - kb[0]) // 2 - kb[0], ky - (kb[3] - kb[1]) // 2 - kb[1] - 4), "開", font=f_k, fill=(140, 120, 90, 255))

    cmask = Image.new("L", (957, 1591), 0)
    ImageDraw.Draw(cmask).rounded_rectangle([0, 0, 957, 1591], radius=24, fill=255)
    sim.paste(card, (48, 117), cmask)

    # Real Z-Order Layer 3: Top pendant sits IN FRONT of red packet card!
    if pend is not None:
        top_only = pend.copy()
        ImageDraw.Draw(top_only).rectangle([0, 600, cw, ch], fill=(0, 0, 0, 0))
        sim = Image.alpha_composite(sim, top_only)

    return sim


def render_chat_bubble_real(cover_path: str, bubble_pendant_path: str) -> Image.Image:
    """Render realistic WeChat chat red-packet bubble with 480x384 pendant over right half."""
    cw, ch = 640, 320
    bg = Image.new("RGBA", (cw, ch), (237, 237, 237, 255))
    dr = ImageDraw.Draw(bg)
    dr.rounded_rectangle([24, 68, 84, 128], radius=8, fill=(75, 115, 150, 255))
    dr.text((40, 82), "我", font=find_font(26, True), fill=(255, 255, 255, 255))

    bx0, by0, bx1, by1 = 104, 68, 592, 264
    bw_r, bh_r = bx1 - bx0, by1 - by0
    bub = Image.new("RGBA", (bw_r, bh_r), (250, 157, 59, 255))
    cov_bg = Image.open(cover_path).convert("RGBA")
    c_crop = cov_bg.crop((140, 380, min(920, cov_bg.width), min(940, cov_bg.height))).resize(
        (int(bw_r * 0.62), bh_r), Image.Resampling.LANCZOS
    )
    f_arr = np.clip(np.linspace(0, 220, c_crop.width), 0, 220).astype(np.uint8)[None, :]
    fade = Image.fromarray(np.broadcast_to(f_arr, (bh_r, c_crop.width)).copy(), "L")
    bub.paste(c_crop, (bw_r - c_crop.width, 0), fade)

    bd = ImageDraw.Draw(bub)
    bd.rounded_rectangle([28, 30, 94, 112], radius=8, fill=(232, 78, 66, 255))
    bd.ellipse([48, 56, 74, 82], fill=(248, 208, 108, 255))
    bd.text((120, 52), "恭喜发财，大吉大利", font=find_font(28, True), fill=(255, 255, 255, 255))
    bd.line([(28, 146), (bw_r - 28, 146)], fill=(255, 255, 255, 65), width=1)
    bd.text((28, 158), "微信红包", font=find_font(21, False), fill=(255, 240, 220, 230))
    bm = Image.new("L", (bw_r, bh_r), 0)
    ImageDraw.Draw(bm).rounded_rectangle([0, 0, bw_r, bh_r], radius=12, fill=255)
    bg.paste(bub, (bx0, by0), bm)
    dr.polygon([(bx0, by0 + 24), (bx0 - 10, by0 + 34), (bx0, by0 + 44)], fill=(250, 157, 59, 255))

    pend = Image.open(bubble_pendant_path).convert("RGBA")
    pw, ph = 350, 280
    bg.alpha_composite(pend.resize((pw, ph), Image.Resampling.LANCZOS), (bx1 - pw - 16, by0 - 42))
    return bg


def main() -> None:
    parser = argparse.ArgumentParser(description="Real WeChat UI & Z-Order preview simulator.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cov = sub.add_parser("cover", help="Preview static cover on Open Red Packet UI.")
    p_cov.add_argument("--cover", required=True)
    p_cov.add_argument("--output", required=True)

    p_pen = sub.add_parser("pendants", help="Preview full Cover Pendant + Bubble Pendant with real WeChat Z-Order.")
    p_pen.add_argument("--cover", required=True)
    p_pen.add_argument("--cover-pendant", required=True)
    p_pen.add_argument("--bubble-pendant", required=True)
    p_pen.add_argument("--output", required=True)

    args = parser.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)

    if args.cmd == "cover":
        sim = render_open_packet_real_zorder(args.cover)
        sim.resize((526, 873), Image.Resampling.LANCZOS).convert("RGB").save(args.output)
        print(f"[OK] Saved cover preview: {args.output}")
    elif args.cmd == "pendants":
        left = render_open_packet_real_zorder(args.cover, args.cover_pendant).resize((500, 829), Image.Resampling.LANCZOS)
        chat = render_chat_bubble_real(args.cover, args.bubble_pendant)
        # Official 96/216/72 pink validator check for bubble pendant
        b_pend = Image.open(args.bubble_pendant).convert("RGBA")
        val = Image.new("RGBA", (480, 384), (255, 255, 255, 255))
        ov = Image.new("RGBA", (480, 384), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([0, 96, 479, 311], fill=(255, 192, 195, 255))
        val = Image.alpha_composite(Image.alpha_composite(val, ov), b_pend).resize((480, 384), Image.Resampling.LANCZOS)

        board = Image.new("RGB", (500 + 640 + 72, 829 + 80), (26, 22, 24))
        dr = ImageDraw.Draw(board)
        dr.text((36, 18), "微信红包封面挂件 & 气泡挂件 · 真机 Z-Order 层级与 96/216/72 校验预览", font=find_font(22, True), fill=(247, 224, 178))
        board.paste(left.convert("RGB"), (24, 60))
        board.paste(chat.convert("RGB"), (548, 60))
        board.paste(val.convert("RGB"), (628, 410))
        dr.text((628, 804), "气泡挂件官方 96/216/72 不可编辑区校验", font=find_font(16, False), fill=(220, 210, 205))
        board.save(args.output, optimize=True)
        print(f"[OK] Saved full pendant preview: {args.output}")


if __name__ == "__main__":
    main()
