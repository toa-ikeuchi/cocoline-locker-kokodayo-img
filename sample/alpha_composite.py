from PIL import Image

bg = Image.open('../raw/base.png').convert('RGBA')
img = Image.open('../raw/koko.png').convert('RGBA')

# 背景と同サイズの透明な画像を生成
img_clear = Image.new("RGBA", bg.size, (255, 255, 255, 0))

h_desired = 50
w = int(img.size[0] / img.size[1] * h_desired)
im_resize = img.resize(size=(w, h_desired), resample=Image.LANCZOS)

# 透明画像の上にペースト
img_clear.paste(im_resize, (900, 1350))
# img_clear.paste(im_resize, (200, 1350))

# 重ね合わせる
bg = Image.alpha_composite(bg, img_clear)

bg.save('success.png')
