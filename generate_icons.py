from PIL import Image, ImageDraw

BG = (10, 14, 26, 255)        # #0a0e1a
CYAN = (0, 255, 204, 255)     # #00ffcc
RED = (239, 71, 111, 255)     # #ef476f
BODY = (22, 33, 62, 255)      # #16213e


def draw_icon(size):
    s = size
    img = Image.new("RGBA", (s, s), BG)
    d = ImageDraw.Draw(img)
    u = s / 512.0

    # 圆角背景
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(96 * u), fill=BG)

    # 四个旋翼位置
    rotors = [
        (128, 128),
        (384, 128),
        (384, 384),
        (128, 384),
    ]
    rotor_r = int(86 * u)
    for cx, cy in rotors:
        cx, cy = int(cx * u), int(cy * u)
        # 旋翼外圈
        d.ellipse([cx - rotor_r, cy - rotor_r, cx + rotor_r, cy + rotor_r],
                  outline=CYAN, width=max(2, int(10 * u)))
        # 桨叶示意
        d.ellipse([cx - int(18 * u), cy - int(18 * u),
                   cx + int(18 * u), cy + int(18 * u)], fill=CYAN)

    # 机臂
    for cx, cy in rotors:
        cx, cy = int(cx * u), int(cy * u)
        d.line([int(256 * u), int(256 * u), cx, cy], fill=CYAN, width=max(2, int(12 * u)))

    # 中央机身
    bw, bh = int(132 * u), int(88 * u)
    bx0, by0 = int(256 * u) - bw // 2, int(256 * u) - bh // 2
    d.rounded_rectangle([bx0, by0, bx0 + bw, by0 + bh],
                        radius=int(24 * u), fill=BODY, outline=CYAN,
                        width=max(2, int(8 * u)))

    # 红十字救援标识
    cr = int(30 * u)
    cx, cy = int(256 * u), int(256 * u)
    arm = int(9 * u)
    d.rectangle([cx - cr, cy - arm, cx + cr, cy + arm], fill=RED)
    d.rectangle([cx - arm, cy - cr, cx + arm, cy + cr], fill=RED)

    return img


for size in (192, 512):
    draw_icon(size).save(f"icon-{size}.png")
    print(f"icon-{size}.png")
