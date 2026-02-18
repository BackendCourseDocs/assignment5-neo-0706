from fastapi import FastAPI
from pydantic import BaseModel , Field

app = FastAPI()

@app.get('/')
async def read_root():
    return {"message" : "Hello"}
Books=[]

class Book (BaseModel):
    id : int
    title : str = Field (... , min_length= 3 , max_length=100 )
    author : str
    image_url : str

@app.post('/create-book')
async def create(book : Book):
    Books.append(book)
    return {"message" : "book successfuly add"}
@app.get('/search')
async def search(book : str):
    


