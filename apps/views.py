from django.shortcuts import render

from apps.models import Product


def index_page(request):
    context = {
        'products': Product.objects.all()
    }
    return render(request, "apps/index.html", context)