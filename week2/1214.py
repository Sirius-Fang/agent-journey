from fastapi import FastAPI, Path, Query
from pydantic import BaseModel, Field

app = FastAPI()

@app.get("/")
async def root():
    return 1


# 路径参数
@app.get("/book/{id}")
async def get_id(id: int = Path(gt=0, le=100, description="书的id，在0-100之间")):
    return {"id": id, "title": f"这是第{id}本书"}

@app.get("/author/{name}")
async def get_name(name: str = Path(min_length=2, max_length=10, description="作者姓名，长度在2-10之间")):
    return {"name": name, "title": f"这是{name}的信息"}


# 查询参数
@app.get("/news/news_list")
async def get_news_list(
    skip: int = Query(0, le=100, description="跳过的记录数"),  # 选填
    limit: int = Query(description="返回的记录数"),  # 必填
):
    return {"skip": skip, "limit": limit}


# 请求体参数
class User(BaseModel):
    username: str = Field("张三", min_length=2, max_length=10, description="用户名，长度2-10")
    password: str = Field(min_length=2, max_length=10)

@app.post("/register")
async def register(user: User):
    return user