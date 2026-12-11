
import json
from django.conf import settings
from django.shortcuts import render
from django.http import Http404


def load_articles():
    json_path = settings.BASE_DIR / 'data' / 'articles.json'

    with open(json_path, 'r', encoding='utf-8') as file:
        return json.load(file)


def article_list(request):
    articles = load_articles()

    return render(request, 'articles/article_list.html', {
        'articles': articles
    })


def article_detail(request, article_id):
    articles = load_articles()

    article = next(
        (item for item in articles if item['id'] == article_id),
        None
    )

    if article is None:
        raise Http404("مقاله موردنظر پیدا نشد.")

    return render(request, 'articles/article_detail.html', {
        'article': article
    })

def article_add(request):
    return render(request, 'articles/article_add.html')


def dashboard(request):
    articles = load_articles()

    return render(request, 'dashboard.html', {
        'articles': articles
    })

def account(request):
    return render(request, 'account.html')

def study_materials(request):
    return render(request, 'study_materials.html')