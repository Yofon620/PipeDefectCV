import time, os
from watchdog.events import FileSystemEventHandler
from stitcher import stitch_9, find_jpg_batch
from model_api import call_model

class JpgHandler(FileSystemEventHandler):
    def __init__(self, watch_dir, push):
        super().__init__()
        self.watch_dir = watch_dir
        self.push = push
        # 第一次启动时把已有文件扫一遍
        self.scan_existing()

    # 新增文件
    def on_created(self, event):
        if event.is_directory:
            return
        if event.src_path.lower().endswith(".jpg"):
            self.process()

    def scan_existing(self):
        self.process()

    def process(self):
        """每凑够 9 张就拼一次"""
        batch = find_jpg_batch(self.watch_dir)
        if len(batch) >= 9:
            out_path = self.watch_dir / "stitched.jpg"
            stitch_9(batch[:9], out_path)
            self.push(f"拼接完成：{out_path.name}")
            # 模型推理
            result = call_model(out_path)
            self.push(f"模型返回：{result}", typ="result")
            # 可选：把用过的文件移动到 done 目录，避免重复