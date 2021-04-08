from PIL import Image, ImageDraw
from operator import add
from csv import reader
import pandas as pd

import consts


# 作成するファイル名
filename_output = [
    'N-maru1',
    'N-maru2',
    'N-maru3',
    'N-maru4',
    'N-maru5',
    'N-maru6',
]

# df = pd.read_csv('../locker-kokodayo/functions/consts/locker_addressed.csv')
# locker_addresses = df['locker-address'].tolist()


# def locker_address2filename(locker_address):
#     elements = locker_address.split('-')
#     return elements[0] + '-' + elements[1].replace('①', 'maru1').replace(
#         '②', 'maru2').replace('③', 'maru3')


# filename_output = map(locker_address2filename, locker_addresses)

# print(df)
# print("df['locker-address'].tolist(): ", df['locker-address'].tolist())

w_box = 10
h_box = 25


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

    ul = (center_marux[0] - w_box//2, center_marux[1] - h_box//2)
    lr = (center_marux[0] + w_box//2, center_marux[1] + h_box//2)

    # print('ul: ', ul)
    # print('lr: ', lr)
    draw.rectangle((ul[0], ul[1], lr[0], lr[1]), outline=(255, 0, 0), width=5)
    # (左上のx座標, 左上のy座標, 右下のx座標, 右下のy座標)

    im.save('./output/' +
            alpha_i +
            '_' + maru_i +
            '.png', quality=95)
