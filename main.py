import requests
import smtplib

API_KEY = "2f74d5875601fb228ee76279f956ad8f"
MY_EMAIL = "sunandarwin20220925@gmail.com"
PASSWORD = "ifcu drur jxsw ufya"

parameters = {
    "lat":  41.786510,
    "lon": -86.362541,
    "appid": API_KEY,
    "cnt": 4
}

response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast", params=parameters)
response.raise_for_status()
data = response.json()
# print(json.dumps(data))


check_list = ([item["weather"][0]["id"] for item in data["list"]])
any_rain = any(code < 700 for code in check_list)
if (any_rain):
    print("Bring an Umbrella!")
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(MY_EMAIL, PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject: Rainy alert! \n\nBring an Umbrella"
        )
        
