from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from django.http import Http404
from .models import Category, Product

def product_list(request, category_slug=None):
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)

    # 1. Filter by Category if selected
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    # 2. Filter by Search Query if submitted
    query = request.GET.get('q')
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    return render(request, 'products/list.html', {
        'category': category,
        'categories': categories,
        'products': products,
        'query': query,
    })

from django.shortcuts import render
from django.http import Http404
from .models import Product

def product_detail(request, category_slug, slug):
    product = Product.objects.filter(
        category__slug=category_slug, 
        slug=slug, 
        available=True
    ).first()
    
    if not product:
        raise Http404("Product not found")
        
    return render(request, 'products/detail.html', {
        'product': product,
    })

