from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def hello():
    return {'message':'this is the message'}

@app.get('/about')
def about():
    return {'message':'this is the about'}