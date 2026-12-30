from fastapi import FastAPI
app = FastAPI()

data = [{
    "name":"IQOO",
    "price":25000,
    "RAM" : "35gb"
},
{
    "name":"APPLE",
    "price":60000,
    "RAM" : "35gb"

},
{
    "name":"Samsung",
    "price":50000,
    "RAM" : "35gb"
}]

@app.get("/products")
def req_root():
    return data
