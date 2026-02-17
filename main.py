from fastapi import FastAPI

from pydantic import BaseModel
app=FastAPI()
@app.get('/about')
def about():
              return ("message: hellow sreelekha this is fabout page")
@app.get('/home')
def home():
              return ("message:hello i am home page")
@app.get('/')
def s():
              return ("hi iam sreelekha hi,")
