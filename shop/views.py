from django.shortcuts import render, get_object_or_404
from .models import Category, Product
from django.core.paginator import Paginator
from django.db.models import Q
from cart.forms import CartAddProductForm

def product_list(request, category_slug=None):
    if request.path == '/':
        products = Product.objects.filter(available=True, is_popular=True).order_by('name')[:4]
        return render(request, 'shop/product/list.html', {'products': products})

    category = None
    products = Product.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    query = request.GET.get('q', '').strip()
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    sort = request.GET.get('sort', 'name')
    products = products.order_by(sort)

    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'shop/product/catalog.html', {
        'category': category,
        'products': page_obj,
        'query': query,
        'sort': sort,
    })

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id=id, slug=slug, available=True)
    cart_product_form = CartAddProductForm()
    return render(request, 'shop/product/detail.html', {
        'product': product, 
        'cart_product_form': cart_product_form
    })
