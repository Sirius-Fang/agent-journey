from fastapi import FastAPI, HTTPException, Depends, Path
from fastapi.responses import HTMLResponse,FileResponse
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}


# html响应
@app.get("/html", response_class=HTMLResponse)
async def get_html():
    return "<h1>Hello World</h1>"

# file响应
@app.get("/file", response_class=FileResponse)
async def get_file():
    path = r"D:\Sirius\Desktop\其他\头像.jpeg"
    return path

# 校验json响应
class News(BaseModel):
    id: int
    title: str
    content: str

@app.get("/news/{id}", response_model=News)
async def get_news(id: int):
    id_list = [1, 2, 3, 4, 5, 6]
    if id not in id_list:
        raise HTTPException(404, "Not Found")

    return {
        "id": id,
        "title": f"这是第{id}本书",
        "content": "这是一本好书",
    }

# 中间件
@app.middleware("http")
async def middleware(request, call_next):
    print("请求处理")
    response = await call_next(request)
    print("响应处理")
    return response

# 依赖注入
async def get_id(id: int = Path(gt=0, le=100, description="书的id，在0-100之间")):
    return {"id": id, "title": f"这是第{id}本书"}

@app.get("/depends/{id}")
async def depends(book = Depends(get_id)):
    return book