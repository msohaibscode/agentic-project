from fastapi import FastAPI
from routes.post_route import postRoute
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel  


#this is my first code that can be use to create fastapi route 
app=FastAPI()
@app.get("/")
def root():
    print("server is runing successuly ....")
    return{"masssage":"server is runing successuly ...."}  



# Example of using Pydantic model for request body

class User(BaseModel):
    name: str
    age: int
@app.post("/user")
async def def_user(user: User):
    return {"message": "User created successfully",
            "user.name": user.name,
            "user.age": user.age
            }   

# CORS Middleware configuration

app.add_middleware(
    CORSMiddleware,
    allow_origins=["/posts"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router( postRoute , prefix="/posts", tags=["posts"])