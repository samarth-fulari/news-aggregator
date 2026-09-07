from django.shortcuts import render
from django.http import HttpResponse
from config import url, API_KEY
import requests
from urllib.parse import quote
from .models import Article

def get_news(url):
    try:
        response = requests.get(url)
    except Exception:
        return None

    if response.status_code == 200:
        data = response.json()
        return data["articles"]

    return None

def category(request, category):

    if category not in ["sports", "technology", "business", "entertainment"]:
        return render(request, "news/home.html", {"error": "Invalid category."})

    url = f"https://gnews.io/api/v4/top-headlines?category={category}&apikey={API_KEY}"

    articles = get_news(url)

    if articles is None:
        return render(request, "news/home.html", {"error": "Unable to fetch news."})

    return render(request, "news/home.html", {"articles": articles})


# Create your views here.
def home(request):

    query = request.GET.get("q","")
    if query:
        url = f"https://gnews.io/api/v4/search?q={quote(query)}&apikey={API_KEY}"
    else:
        url = f"https://gnews.io/api/v4/top-headlines?apikey={API_KEY}"

    articles = get_news(url)

    for article in articles:
        Article.objects.get_or_create(
            url=article["url"],
            defaults={
                "title": article["title"],
                "description": article["description"],
            }
        )

    if articles is None:
        return render(request, "news/home.html", {"error": "Unable to fetch news."})
    
    return render(request, "news/home.html", {"articles": articles})

def sports(request):
    url = f"https://gnews.io/api/v4/top-headlines?category=sports&apikey={API_KEY}"

    articles = get_news(url)

    if articles is None:
        return render(request, "news/sports.html", {"error": "Unable to fetch news."})

    return render(request, "news/sports.html", {"articles": articles})

def bookmark(request):
    url = request.GET.get("url")
    article = Article.objects.get(url=url)

    article.bookmarked = True
    article.save()
    
    return HttpResponse(article.title)
