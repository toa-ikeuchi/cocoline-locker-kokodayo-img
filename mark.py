from PIL import Image, ImageDraw
from operator import add
from csv import reader
import pandas as pd

import consts

# ----
# 赤四角形のサイズ
w_box_portrait = 10
h_box_portrait = 25
# 「ココ」画像のサイズ
h_desired = 50


# ----- 作成するファイル名
# filename_output = [
#     'D-maru1',
#     'D-maru2',
#     'D-maru3',
#     'D-maru4',
#     'D-maru5',
# ]

df = pd.read_csv("../cocoline2/functions/consts/locker_addresses.csv")
locker_addresses = df["locker_address"].tolist()


def locker_address2filename(locker_address):
    elements = locker_address.split("-")
    return (
        elements[0]
        + "-"
        + elements[1]
        .replace("①", "maru1")
        .replace("②", "maru2")
        .replace("③", "maru3")
        .replace("④", "maru4")
        .replace("⑤", "maru5")
        .replace("⑥", "maru6")
        .replace("⑦", "maru7")
    )


filename_output = map(locker_address2filename, locker_addresses)


for filename_i in filename_output:
    [alpha_i, maru_i] = filename_i.split("-")

    # -- 地図画像
    im_base = Image.open("./raw/base.png")
    draw = ImageDraw.Draw(im_base)

    # ---- 「ココ」画像のリサイズ
    im_koko = Image.open("./raw/koko.png").convert("RGBA")
    w = int(im_koko.size[0] / im_koko.size[1] * h_desired)
    im_koko_resize = im_koko.resize(size=(w, h_desired), resample=Image.LANCZOS)

    # ---- 「ココ」画像の合成準備
    # 背景と同サイズの透明な画像を生成
    img_clear = Image.new("RGBA", im_base.size, (255, 255, 255, 0))

    # 元画像の輝度を落とす（マーキングを目立たせるため）
    # ToDo

    # ---- 指定座標を計算し、四角を描画する
    # 各アルファベットの丸1
    center_maruichi = consts.center_maruichi[alpha_i]

    # 各アルファベットの丸1~4
    delta = consts.center_offset[alpha_i][maru_i]
    center_marux = tuple(map(add, center_maruichi, delta))

    if alpha_i + "-" + maru_i in consts.is_landscape:
        height = w_box_portrait // 2
        width = h_box_portrait // 2
    else:
        width = w_box_portrait // 2
        height = h_box_portrait // 2

    ul = (center_marux[0] - width, center_marux[1] - height)
    lr = (center_marux[0] + width, center_marux[1] + height)

    draw.rectangle((ul[0], ul[1], lr[0], lr[1]), outline=(255, 0, 0), width=5)
    # (左上のx座標, 左上のy座標, 右下のx座標, 右下のy座標)

    # ---- 「ココ」画像を合成する
    img_clear.paste(
        im_koko_resize,
        (center_marux[0] + w_box_portrait * 2, center_marux[1] - h_desired // 2),
    )
    im_base = Image.alpha_composite(im_base, img_clear)

    im_base.save("./output/" + alpha_i + "-" + maru_i + ".png", quality=95)

    print(alpha_i + "-" + maru_i + " done...")
