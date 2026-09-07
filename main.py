import requests
from newsproject.config import url, API_KEY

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
