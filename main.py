import requests
from twilio.rest import Client

API_KEY = "2f74d5875601fb228ee76279f956ad8f"
account_sid = "twilio account"
auth_token = "twilio auth token"


parameters = {
    "lat":  53.726669,
    "lon": -127.647621,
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
    client = Client(account_sid, auth_token)
    message = client.messages .create(
        body = "It's a going to rain today. Remember to bring an ☔️",
        from_ = "twilio virtual number",
        to="twilio verified real number"
    )

    print(message.status)
