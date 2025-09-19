import requests, datetime


baseURL = "https://date.nager.at/api/v3/PublicHolidays/2025/AT"

a = datetime.datetime.today().weekday()
klic = requests.get(baseURL).json()
prosti = 0
for k in klic:
    date = k.get("date").split("-")
    weekDay = datetime.datetime(int(date[0]), int(date[1]), int(date[2])).weekday()
    if weekDay < 5:
        prosti += 1
print(prosti)







