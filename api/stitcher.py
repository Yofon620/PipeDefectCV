from PIL import Image
from pathlib import Path

def find_jpg_batch(folder: Path):
    """按文件名排序列出所有 jpg"""
    return sorted(folder.glob("*.jpg"), key=lambda p: p.name)

def stitch_9(paths, out_path):
    imgs = [Image.open(p) for p in paths]
    w, h = imgs[0].size
    canvas = Image.new("RGB", (w*3, h*3))
    for idx, im in enumerate(imgs[:9]):
        x = (idx % 3) * w
        y = (idx // 3) * h
        canvas.paste(im, (x, y))
    canvas.save(out_path, quality=95)