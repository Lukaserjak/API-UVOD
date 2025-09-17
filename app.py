# API klici (spletni klici)
import requests
# pip install requests


# baseURL = "https://api.chucknorris.io/jokes/random"

baseURL= "https://api.nationalize.io/?name="
ime = input("Vnesi ime: ")
klic = requests.get(baseURL + ime)
print(klic.url)
print(klic.text)
js = klic.json()

print(f"{js.get("count")=}")
print(f"{js.get("name")=}")

drzave = js.get("country")
for d in drzave:
#    print(f"\n{d.get("country_id")}")
    print(f"\n{d.get("country_id")}: {round(d.get("probability")*100)}%")



"""klic = requests.get(baseURL)

print(klic.text)
# če smo 100%, da je response JSON
js = klic.json()
# print(type(js), js)

vic = js.get("value")
print(vic)"""