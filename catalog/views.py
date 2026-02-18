from django.shortcuts import render
from django.db.models import Q
from .models import Product

def product_list(request):
    products = Product.objects.all()
    can_filter = False
    
    if request.user.is_authenticated:
        groups = request.user.groups.values_list('name', flat=True)
        if 'Manager' in groups or 'Administrator' in groups or request.user.is_superuser:
            can_filter = True
    
    if can_filter and request.GET:
        search = request.GET.get('search')
        if search:
            products = products.filter(Q(name__icontains=search))
        sort = request.GET.get('sort')
        if sort == 'price_asc':
            products = products.order_by('price')
        elif sort == 'price_desc':
            products = products.order_by('-price')
    
    return render(request, 'catalog/product_list.html', {
        'products': products,
        'can_filter': can_filter,
        'is_guest': not request.user.is_authenticated
    })