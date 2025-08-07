import uuid, os
from pathlib import Path
from PIL import Image

STATIC_IMGS = Path(__file__).resolve().parent.parent / "static" / "imgs"
STATIC_IMGS.mkdir(parents=True, exist_ok=True)

def run_detect(folder: str):
    folder = Path(folder)
    jpgs   = sorted(folder.glob("*.jpg"))
    if len(jpgs) < 9:
        jpgs = (jpgs * ((9 // len(jpgs)) + 1))[:9]

    # 1. 拼接原图
    before_name = f"{uuid.uuid4().hex}_before.jpg"
    before_path = STATIC_IMGS / before_name
    _stitch(jpgs, before_path)

    # 2. 检测结果（这里只是复制示例，后续换成模型输出）
    after_name = f"{uuid.uuid4().hex}_after.jpg"
    after_path = STATIC_IMGS / after_name
    Image.open(before_path).save(after_path)

    # 3. 返回 /static/imgs/xxx 给前端
    return f"/static/imgs/{before_name}", f"/static/imgs/{after_name}"

def _stitch(paths, out):
    ims = [Image.open(p) for p in paths]
    w, h = ims[0].size
    canvas = Image.new("RGB", (w*3, h*3))
    for i, im in enumerate(ims):
        canvas.paste(im, ((i % 3) * w, (i // 3) * h))
    canvas.save(out, quality=95)