from fastapi import APIRouter
from utils.post_util import hello_word

postRoute = APIRouter()

@postRoute.get("/")
def get_post():
    return{"data":"post"}


@postRoute.get("/{id}")
def get_post(id:int, name:str  , age:int):
    utilfunction=hello_word()
    print(utilfunction)
    return{"data":id,
           "name":name,
           "age":age
           }

@postRoute.post("/create")
async def create_post():
   try:
       return{"data":"post created"}
   except Exception as e:
       return{"error":str(e)}   
   
   
@postRoute.put("/update/{id}")
async def update_post(id:int):
    try:
        return{"data":"post updated"}   
    except Exception as e:   
        return{"error":str(e)}
    
    
@postRoute.delete("/delete/{id}")
async def delete_post(id:int):   
    try:    
        return{"data":"post deleted"}
    except Exception as e:
        return{"error":str(e)}                         
  
   