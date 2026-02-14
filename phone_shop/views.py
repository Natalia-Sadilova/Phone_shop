from django.shortcuts import render
from .models import Phone
from django.shortcuts import render, get_object_or_404

def catalog(request):
    sort = request.GET.get('sort', 'name')
    
    phones = Phone.objects.all()
    
    if sort == 'name':
        phones = phones.order_by('name')
    elif sort == 'min_price':
        phones = phones.order_by('price')    
    elif sort == 'max_price':
        phones = phones.order_by('-price')   
    else:
        phones = phones.order_by('name')    
    
    context = {
        'phones': phones
    }
    return render(request, 'phone_shop.html', context)

def phone_detail(request, slug):
    phone = get_object_or_404(Phone, slug=slug)  
    return render(request, 'phone_detail.html', {'phone': phone})

