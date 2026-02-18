from fastapi import FastAPI , Query
from pydantic import BaseModel , Field
from typing import List , Optional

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
async def search(q: Optional[str] = Query(None, min_length=3, max_length=100),skip: int= Query(0, ge=0),limit:int=Query(5, le=10)):
    results: List = []
    if q == None:
        results = Books
    else :
        for book in Books :
            if q.lower() in book.title.lower() or  q.lower() in book.author.lower() :
                results.append(book)
    return results[skip : skip + limit]



