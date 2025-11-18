from django.shortcuts import render
from app1.models import Products, Categories, Suppliers


def index(request):
    products = Products.objects.all()
    categories = Categories.objects.all()

    context = {
        'products': products,
        'categories': categories,
        'title': 'My Shop'
    }
    return render(request, 'index.html', context)


def suppliers(request):
    suppliers_list = Suppliers.objects.all()

    context = {
        'suppliers': suppliers_list,
        'title': 'Suppliers Page'
    }
    return render(request, 'suppliers_list.html', context)