from fastapi import FastAPI, Form, UploadFile, File
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from api.detect import run_detect     # 具体业务逻辑
import os, uuid

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.post("/api/detect")
async def detect(folder: str = Form(...)):
    """
    1. 监测 folder 内 jpg
    2. 3×3 拼接
    3. 调用模型
    4. 返回两张图 URL
    """
    before_path, after_path = run_detect(folder)
    return {
        "before": f"/static/imgs/{os.path.basename(before_path)}",
        "after":  f"/static/imgs/{os.path.basename(after_path)}"
    }

# 把生成的图片映射出来
app.mount("/static/imgs", StaticFiles(directory="static/imgs"), name="imgs")

@app.get("/")
def index():
    return FileResponse("static/index.html")



if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)