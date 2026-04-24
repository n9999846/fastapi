from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import StreamingResponse
from typing import Optional
import json
app=FastAPI()
class MoselUser(BaseModel):
    id: int
    name: str
    email: str
@app.get("/")
@app.get("/items/{item_id}")
async def readitems(item_id:int):
    return {"itemid:":item_id}
data=[]

@app.post("/postmess/")
async def postmess(usermess:MoselUser):
    userdi=usermess.model_dump()
    data.append(userdi)
    return {"data":data}
@app.get("/users/")
async def getusmess():
    return {"data":data}