import requests

API_KEY = "308d9dcd0b0d9b0428350da357a07f53"

url = f"https://gnews.io/api/v4/top-headlines?apikey={API_KEY}"

def main():
    try:
        response = requests.get(url)
    except Exception as e:
        print("Something went wrong.", e)
        return

    if response.status_code == 200:
        data = response.json()

        for article in data["articles"]:
             print("--------------------------------")
             print("Title : " + article["title"])
             print("Description : ",article["description"])
             print("Published At : " + article["publishedAt"])
             print("URL : " + article["url"])
             print()  
    else:
        print(response.status_code, response.text)

main()
