from fastapi import FastAPI


#this is my first code that can be use to create fastapi route 
app=FastAPI()
@app.get("/login")
def hello_world():
    print("function is runing successuly ....")
    return{"name":"sohaib"}