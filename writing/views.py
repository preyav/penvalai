from django.shortcuts import render, get_object_or_404
from .models import Article


def home(request):
    featured_articles = Article.objects.filter(
        is_published=True,
        is_featured=True
    )[:3]

    latest_articles = Article.objects.filter(
        is_published=True
    )[:6]

    return render(request, "writing/home.html", {
        "featured_articles": featured_articles,
        "latest_articles": latest_articles,
    })


def article_list(request):
    articles = Article.objects.filter(is_published=True)
    return render(request, "writing/article_list.html", {
        "articles": articles,
    })


def article_detail(request, slug):
    article = get_object_or_404(
        Article,
        slug=slug,
        is_published=True
    )
    return render(request, "writing/article_detail.html", {
        "article": article,
    })


def about(request):
    return render(request, "writing/about.html")