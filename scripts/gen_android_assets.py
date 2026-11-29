#!/usr/bin/env python3
"""为 Capacitor Android 工程生成应用图标与主题色资源。

在 `npx cap add android` 之后、`npx cap sync android` 之前运行：
    python3 scripts/gen_android_assets.py

依赖：Pillow（CI 中 pip install pillow）。
"""
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("缺少 Pillow：pip install pillow")

RES = os.path.join("android", "app", "src", "main", "res")
SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}

BG = (151, 42, 33)      # 印章红
FG = (243, 239, 228)    # 纸色
FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    "/System/Library/Fonts/PingFang.ttc",
]


def load_font(px: int, text: str) -> ImageFont.FreeTypeFont | None:
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, px)
            except OSError:
                continue
    return None


def draw_glyph(d: ImageDraw.ImageDraw, px: int, text: str, scale: float = 0.55) -> None:
    f = load_font(int(px * scale), text)
    if f is None:
        d.ellipse([px * 0.32, px * 0.32, px * 0.68, px * 0.68], fill=FG)
        return
    bbox = d.textbbox((0, 0), text, font=f)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((px - w) / 2 - bbox[0], (px - h) / 2 - bbox[1]), text, font=f, fill=FG)


def rounded_icon(px: int) -> Image.Image:
    img = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, px - 1, px - 1], radius=int(px * 0.22), fill=BG)
    draw_glyph(d, px, "佛")
    return img


def circle(img: Image.Image) -> Image.Image:
    px = img.width
    mask = Image.new("L", (px, px), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, px - 1, px - 1], fill=255)
    out = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    out.paste(img, (0, 0), mask)
    return out


def foreground(px: int) -> Image.Image:
    img = Image.new("RGBA", (px, px), (0, 0, 0, 0))
    draw_glyph(ImageDraw.Draw(img), px, "佛", scale=0.5)
    return img


def main() -> None:
    if not os.path.isdir(RES):
        sys.exit(f"找不到 {RES}，请先运行 npx cap add android")
    for dpi, px in SIZES.items():
        d = os.path.join(RES, f"mipmap-{dpi}")
        os.makedirs(d, exist_ok=True)
        rounded_icon(px).save(os.path.join(d, "ic_launcher.png"))
        circle(rounded_icon(px)).save(os.path.join(d, "ic_launcher_round.png"))
        foreground(px).save(os.path.join(d, "ic_launcher_foreground.png"))
        Image.new("RGBA", (px, px), BG + (255,)).save(
            os.path.join(d, "ic_launcher_background.png")
        )
    # 自适应图标底色 + 应用主题色
    values = os.path.join(RES, "values")
    os.makedirs(values, exist_ok=True)
    with open(os.path.join(values, "ic_launcher_background.xml"), "w") as f:
        f.write("<?xml version='1.0' encoding='utf-8'?>\n"
                "<resources>\n"
                "    <color name=\"ic_launcher_background\">#972A21</color>\n"
                "</resources>\n")
    with open(os.path.join(values, "colors.xml"), "w") as f:
        f.write("<?xml version='1.0' encoding='utf-8'?>\n"
                "<resources>\n"
                "    <color name=\"colorPrimary\">#2D4A3E</color>\n"
                "    <color name=\"colorPrimaryDark\">#22392F</color>\n"
                "    <color name=\"colorAccent\">#972A21</color>\n"
                "</resources>\n")
    print("android assets generated:", RES)


if __name__ == "__main__":
    main()
