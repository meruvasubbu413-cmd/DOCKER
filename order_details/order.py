from fastapi import FastAPI
app = FastAPI()

order={}

@app.post("/order")
def req_root(data:dict):
    global order
    order = data
    return {"message":"order confirmed"}

@app.get("/status")
def req_root():
    return {"Message":"order successfully place","order":order}
