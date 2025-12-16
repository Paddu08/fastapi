from typing import Union
from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import Body
app = FastAPI()


class Item(BaseModel): # similar to dtp will describe data need in the request
    name:str
    price:int
    tax:Optional[float]


@app.get("/")
def hello():
    return {"Hello": "World"}


@app.get("/items/{item_name}")
def read_item(item_name: str, company_number: int):
    return {"item_id": item_name, "q":company_number}
class Test(BaseModel):
    name:str
    tax:Optional[int]=None


@app.post("/items/post")
def post_item(item:Test,q=str):# query param passed as argument 

    
    return {item.q}

    
