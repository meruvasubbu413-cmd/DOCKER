from fastapi import FastAPI
app = FastAPI()


@app.get("/payment_status")
def req_root():
    return {"Message":"Payment Successfull"}
