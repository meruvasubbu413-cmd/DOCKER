import requests
data = {
    "name":"IQOO",
    "Price":25000,
    "RAM":"35GB"
}
response = requests.post("http://127.0.0.1:8000/order",json=data)
respons=requests.get("http://127.0.0.1:8000/status")
print("HI CUSTOMER")
print(response.json())
print(respons.json())