from PIL import Image, ImageDraw
from operator import add
from csv import reader
import pandas as pd

import consts


# 作成するファイル名
# filename_output = [
#     'D-maru1',
#     'D-maru2',
#     'D-maru3',
#     'D-maru4',
#     'D-maru5',
# ]

df = pd.read_csv('../locker-kokodayo/functions/consts/locker_addresses.csv')
locker_addresses = df['locker_address'].tolist()


def locker_address2filename(locker_address):
    elements = locker_address.split('-')
    return elements[0] + '-' + elements[1].replace('①', 'maru1').replace(
        '②', 'maru2').replace('③', 'maru3').replace('④', 'maru4').replace(
        '⑤', 'maru5').replace('⑥', 'maru6').replace('⑦', 'maru7')


filename_output = map(locker_address2filename, locker_addresses)

# print(df)
# print("df['locker-address'].tolist(): ", df['locker-address'].tolist())

w_box_portrait = 10
h_box_portrait = 25


# filename_i = filename_output[0]
for filename_i in filename_output:

    [alpha_i, maru_i] = filename_i.split('-')
    # print('alpha_i: ', alpha_i)
    # print('maru_i: ', maru_i)

    # -- 地図画像
    im = Image.open('./raw/base.png')
    draw = ImageDraw.Draw(im)
    # 元画像の輝度を落とす（マーキングを目立たせるため）
    # ToDo

    # -- 指定座標を計算し、四角を描画する
    # 各アルファベットの丸1
    # alpha_i = "J"
    center_maruichi = consts.center_maruichi[alpha_i]

    # 各アルファベットの丸1~4
    # maru_i = "maru2"
    delta = consts.center_offset[alpha_i][maru_i]
    center_marux = tuple(map(add, center_maruichi,
                             delta))

    if alpha_i + "-" + maru_i in consts.is_landscape:
        height = w_box_portrait//2
        width = h_box_portrait//2
    else:
        width = w_box_portrait//2
        height = h_box_portrait//2

    ul = (center_marux[0] - width, center_marux[1] - height)
    lr = (center_marux[0] + width, center_marux[1] + height)

    # print('ul: ', ul)
    # print('lr: ', lr)
    draw.rectangle((ul[0], ul[1], lr[0], lr[1]), outline=(255, 0, 0), width=5)
    # (左上のx座標, 左上のy座標, 右下のx座標, 右下のy座標)

    im.save('./output/' +
            alpha_i +
            '-' + maru_i +
            '.png', quality=95)

    print(alpha_i + '-' + maru_i + " done...")
