from django.test import TestCase
from .models import Article

# Create your tests here.

class ArticleTest(TestCase):

    def test_article_creation(self):
        article = Article.objects.create(title="Test Article", description="This is a test article.", url="https://example.com/test")

        self.assertEqual(article.title, "Test Article")
        self.assertEqual(article.description, "This is a test article.")
        self.assertEqual(article.url, "https://example.com/test")
        self.assertEqual(article.bookmarked, False)

