#!/usr/bin/env python3
"""Export WeChat Red Packet static cover (957x1278 <=500KB) and cover story posters (750x1250 <=300KB)."""

import argparse
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps


def find_font(size: int, style: str = "sans") -> ImageFont.FreeTypeFont:
    win_dir = r"C:\Windows\Fonts"
    if style == "serif":
        candidates = [
            os.path.join(win_dir, "STZHONGS.TTF"),
            os.path.join(win_dir, "STSONG.TTF"),
            os.path.join(win_dir, "simkai.ttf"),
            os.path.join(win_dir, "msyhbd.ttc"),
        ]
    elif style == "bold":
        candidates = [
            os.path.join(win_dir, "msyhbd.ttc"),
            os.path.join(win_dir, "simhei.ttf"),
        ]
    else:
        candidates = [
            os.path.join(win_dir, "msyh.ttc"),
            os.path.join(win_dir, "simhei.ttf"),
        ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def save_jpeg_under_limit(img_rgb: Image.Image, output_path: str, max_kb: int) -> tuple[int, int]:
    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    max_bytes = max_kb * 1024
    chosen_q = 95
    for q in range(95, 55, -2):
        img_rgb.save(output_path, format="JPEG", quality=q, optimize=True, progressive=True)
        sz = os.path.getsize(output_path)
        if sz <= max_bytes:
            chosen_q = q
            return sz, chosen_q
    return os.path.getsize(output_path), chosen_q


def export_cover(input_path: str, output_path: str, max_kb: int = 485) -> None:
    im = Image.open(input_path).convert("RGB")
    fitted = ImageOps.fit(im, (957, 1278), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    sz, q = save_jpeg_under_limit(fitted, output_path, max_kb)
    print(f"[OK] Static Cover: {output_path} | 957x1278 | {sz / 1024:.1f} KB (q={q}, limit <=500KB)")


def export_story(
    input_path: str,
    out_clean: str,
    out_titled: str | None,
    kicker: str,
    title: str,
    subtitle: str,
    seal: str,
    max_kb: int = 290,
) -> None:
    w, h = 750, 1250
    im = Image.open(input_path).convert("RGB")
    base = ImageOps.fit(im, (w, h), method=Image.Resampling.LANCZOS, centering=(0.5, 0.55))

    sz_c, qc = save_jpeg_under_limit(base, out_clean, max_kb)
    print(f"[OK] Story Clean:  {out_clean} | 750x1250 | {sz_c / 1024:.1f} KB (q={qc}, limit <=300KB)")

    if not out_titled:
        return

    poster = base.convert("RGBA")
    f_main = find_font(78, "serif")
    f_sub = find_font(25, "sans")
    f_tag = find_font(19, "sans")
    f_seal = find_font(21, "serif")

    sh_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh_layer)
    tx_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    td = ImageDraw.Draw(tx_layer)

    # Kicker
    if kicker:
        kb = td.textbbox((0, 0), kicker, font=f_tag)
        kx = (w - (kb[2] - kb[0])) // 2
        ky = 92
        sd.text((kx, ky + 2), kicker, font=f_tag, fill=(65, 5, 8, 175))
        td.text((kx, ky), kicker, font=f_tag, fill=(246, 214, 152, 230))

    # Main headline on a SINGLE shared baseline (prevents vertical drift on glyphs like '一')
    chars = list(title)
    spacing = 16
    adv_ws = [int(round(f_main.getlength(c))) for c in chars]
    total_mw = sum(adv_ws) + spacing * max(0, len(chars) - 1)
    mx = (w - total_mw) // 2
    my = 128

    text_mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(text_mask)
    cur_x = mx
    for c, aw in zip(chars, adv_ws):
        sd.text((cur_x, my + 5), c, font=f_main, fill=(58, 4, 8, 200))
        md.text((cur_x, my), c, font=f_main, fill=255)
        cur_x += aw + spacing

    # Vertical metallic 24K gold gradient for title
    g_strip = Image.new("RGB", (1, 100))
    for i in range(100):
        t = i / 99.0
        if t < 0.45:
            u = t / 0.45
            col = (
                int(255 + (249 - 255) * u),
                int(245 + (214 - 245) * u),
                int(206 + (120 - 206) * u),
            )
        else:
            u = (t - 0.45) / 0.55
            col = (
                int(249 + (212 - 249) * u),
                int(214 + (146 - 214) * u),
                int(120 + (46 - 120) * u),
            )
        g_strip.putpixel((0, i), col)
    grad = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    grad.paste(g_strip.resize((w, 96), Image.Resampling.BILINEAR).convert("RGBA"), (0, my + 4))

    # Optional red seal stamp
    if seal:
        seal_x, seal_y = cur_x + 4, my + 16
        td.rounded_rectangle(
            [seal_x, seal_y, seal_x + 30, seal_y + 30],
            radius=5,
            fill=(196, 22, 28, 238),
            outline=(248, 212, 136, 215),
            width=1,
        )
        sb = td.textbbox((0, 0), seal, font=f_seal)
        td.text(
            (
                seal_x + (30 - (sb[2] - sb[0])) // 2 - sb[0],
                seal_y + (30 - (sb[3] - sb[1])) // 2 - sb[1] - 1,
            ),
            seal,
            font=f_seal,
            fill=(255, 240, 200, 255),
        )

    # Subtitle + hairline divider
    if subtitle:
        sub_b = td.textbbox((0, 0), subtitle, font=f_sub)
        sub_x = (w - (sub_b[2] - sub_b[0])) // 2
        sub_y = 234
        sd.text((sub_x, sub_y + 2), subtitle, font=f_sub, fill=(65, 5, 8, 185))
        td.text((sub_x, sub_y), subtitle, font=f_sub, fill=(252, 232, 186, 245))
        ly = sub_y + 42
        td.line([(w // 2 - 120, ly), (w // 2 + 120, ly)], fill=(246, 206, 126, 140), width=1)
        td.ellipse([w // 2 - 3, ly - 3, w // 2 + 3, ly + 3], fill=(252, 226, 158, 215))

    sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(4))
    poster = Image.alpha_composite(poster, sh_layer)
    gold_txt = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gold_txt.paste(grad, (0, 0), text_mask)
    poster = Image.alpha_composite(poster, gold_txt)
    poster = Image.alpha_composite(poster, tx_layer)

    sz_t, qt = save_jpeg_under_limit(poster.convert("RGB"), out_titled, max_kb)
    print(f"[OK] Story Titled: {out_titled} | 750x1250 | {sz_t / 1024:.1f} KB (q={qt}, limit <=300KB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="WeChat Red Packet static cover & cover story exporter.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_cov = sub.add_parser("cover", help="Export 957x1278 static cover <=500KB.")
    p_cov.add_argument("--input", required=True)
    p_cov.add_argument("--output", required=True)
    p_cov.add_argument("--max-kb", type=int, default=485)

    p_st = sub.add_parser("story", help="Export 750x1250 cover story posters <=300KB.")
    p_st.add_argument("--input", required=True)
    p_st.add_argument("--out-clean", required=True)
    p_st.add_argument("--out-titled", default=None)
    p_st.add_argument("--kicker", default="· 新 春 开 运 · 封 面 故 事 ·")
    p_st.add_argument("--title", default="福运临门")
    p_st.add_argument("--subtitle", default="祝你新年大吉 · 万事顺遂")
    p_st.add_argument("--seal", default="吉")
    p_st.add_argument("--max-kb", type=int, default=290)

    args = parser.parse_args()
    if args.cmd == "cover":
        export_cover(args.input, args.output, args.max_kb)
    elif args.cmd == "story":
        export_story(
            args.input,
            args.out_clean,
            args.out_titled,
            args.kicker,
            args.title,
            args.subtitle,
            args.seal,
            args.max_kb,
        )


if __name__ == "__main__":
    main()
