from typing import List,Dict,Tuple
from pydantic import BaseModel, Field
from fastapi import FastAPI, Body, Path, Query
app = FastAPI()

class Supplier(BaseModel):
    id:int
    suppliername:str
class Product(BaseModel):
    id:int
    prodname:str
    price:float
    supp:Supplier
class Customer(BaseModel):
    id:int
    customerName:str
    product:Tuple[Product]


# class Percent(BaseModel):
#     id:int
#     name:str = Field(None, title="Student is required", max_length=20)
#     percent_mark:float
# data = {
#     'id': 1,
#     'name': "Josiah5x",
#     'subject':["Math","Biology", "Chemistry"]
# }

@app.post("/marks/")
async def customer(c1:Customer):
    return c1