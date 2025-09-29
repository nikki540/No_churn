import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "tenure": 5,
    "MonthlyCharges": 70.35,
    "TotalCharges": 350.0,
    "Contract_One year": 0,
    "Contract_Two year": 0,
    "InternetService_Fiber optic": 1,
    "InternetService_No": 0,
    "PaymentMethod_Credit card (automatic)": 0,
    "PaymentMethod_Electronic check": 1,
    "PaymentMethod_Mailed check": 0,
    "PaymentMethod_Bank transfer (automatic)": 0
}

response = requests.post(url, json=data)
print(response.json())
