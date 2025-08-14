from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from myproject import models
from myproject.models import *
from myproject.forms import CustomRegisterForm, LoginForm
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate, login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from django.db.models import Q
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.db import transaction
# Create your views here.
@csrf_exempt
@require_POST
def set_currency(request):
    currency_code = request.POST.get('currency')
    if currency_code:
        request.session['currency'] = currency_code
        return JsonResponse({'status': 'success', 'message': f'Валюта изменена на {currency_code}'})
    return JsonResponse({'status': 'error', 'message': 'Неверный код валюты'}, status=400)

def home(request):
    query = request.GET.get('q') 
    current_currency = request.session.get('currency', 'RUB')
    if query:
        products = Products.objects.filter(Q(title__icontains=query) | Q(brand__icontains=query))
    else:
        products = Products.objects.all()
    context = {
        'products': products,
        'query': query, 
        'current_currency': current_currency,
    }
    return render(request, 'index.html', context)

def dilivery(request):
    return render(request, 'dilivery.html')

def favorite(request):
    return render(request, 'favorite.html')

def buscet(request):
    return render(request, 'buscet.html')

def homepage(request):
    return render(request, 'index.html')


def register(request):
    form = CustomRegisterForm() #формирование формы
    if request.method == 'POST': #проверка на то, что метод POST
         form = CustomRegisterForm(request.POST) # получение объекта RegisterUserForm после ввода данных
         if form.is_valid(): # проверка корректности ввода
             form.save() # сохранение объекта в бд
             return redirect('login') # перенаправление на маршрут 'login
    context = {'registerform' : form} # сохранение введенных данных для повторного открытия веб-страницы
    return render(request, 'auth/register.html', context)



def login(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            remember_me = form.cleaned_data.get('remember_me') 

            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request, user)

                if remember_me:
                    request.session.set_expiry(1209600)  
                else:
                    request.session.set_expiry(0)  

                return redirect('personalCabin')

    context = {'loginform': form}
    return render(request, 'auth/login.html', context)

#Личный кабинет
@login_required
def personalCabin(request):
    query = request.GET.get('q') 
    
    if query:
        products = Products.objects.filter(Q(title__icontains=query) | Q(brand__icontains=query))
    else:
        products = Products.objects.all()
    
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_product_ids = CartItem.objects.filter(cart=cart).values_list('product_id', flat=True)

    favorite, _ = Favorite.objects.get_or_create(user=request.user)
    favorite_product_ids = FavoriteItem.objects.filter(favorite=favorite).values_list('product_id', flat=True)

    context = {
        'products': products,
        'query': query,
        'cart_product_ids': list(cart_product_ids), 
        'favorite_product_ids': list(favorite_product_ids), 
        'current_currency': request.session.get('currency', 'RUB'),
    }
    return render(request, 'auth/personalcabin.html', context)
#Оформление заказа
@login_required
@require_POST
def place_order(request):
    try:
        with transaction.atomic():
            cart = Cart.objects.get(user=request.user)
            cart_items = CartItem.objects.filter(cart=cart)

            if not cart_items.exists():
                messages.warning(request, "Ваша корзина пуста.")
                return redirect('user_buscet')
            
            order = Order.objects.create(user=request.user)
            
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    quantity=item.quantity
                )
            cart_items.delete()
            return redirect('user_dilivery')

    except Exception as e:
        messages.error(request, f"Произошла ошибка при оформлении заказа: {e}")
        return redirect('user_buscet')

#получение заказа
@login_required
@require_POST
def receive_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order.is_received = True
    order.save()
    return redirect('user_dilivery')

#раздел доставки
@login_required
def personalCabinDilivery(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'orders': orders,
    }
    return render(request, 'auth/dilivery_user.html', context)

#избранное
@login_required
def personalCabinFavorite(request):
    favorite, created = Favorite.objects.get_or_create(user=request.user)
    favorite_items = FavoriteItem.objects.filter(favorite=favorite)
    context = {
        'favorite_items': favorite_items,
    }
    return render(request, 'auth/favorite_user.html', context)

# Добавление в избранное
@login_required
@require_POST
def favorite_update(request):
    product_id = request.POST.get('product_id')
    
    if not product_id:
        messages.error(request, "Некорректный запрос.")
        return redirect(request.META.get('HTTP_REFERER', 'personalCabin'))

    product = get_object_or_404(Products, id=product_id)
    favorite, _ = Favorite.objects.get_or_create(user=request.user)
    
    try:
        favorite_item = FavoriteItem.objects.get(favorite=favorite, product=product)
        favorite_item.delete()
        
    except FavoriteItem.DoesNotExist:
        FavoriteItem.objects.create(favorite=favorite, product=product)

    return redirect(request.META.get('HTTP_REFERER', 'personalCabin'))

#раздел корзины
@login_required
def personalCabinBuscet(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = CartItem.objects.filter(cart=cart)
    total_price = sum(item.product.price * item.quantity for item in items)

    favorite_product_ids = FavoriteItem.objects.filter(favorite__user=request.user).values_list('product_id', flat=True)

    context = {
        'cart_items': items,
        'total_price': total_price,
        'favorite_product_ids': list(favorite_product_ids),
        'current_currency': request.session.get('currency', 'RUB'),
    }
    return render(request, 'auth/buscet_user.html', context)

#добавление в корзину
@login_required
@require_POST
def cart_update(request):
    product_id = request.POST.get('product_id')
    action = request.POST.get('action')
    
    if not product_id or not action:
        messages.error(request, "Некорректный запрос.")
        return redirect(request.META.get('HTTP_REFERER', 'personalCabin'))

    product = get_object_or_404(Products, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if action == 'add':
        if created:
            cart_item.quantity = 1
            cart_item.save()
        else:
            cart_item.quantity += 1
            cart_item.save()
                        
    elif action == 'remove':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
                        
    elif action == 'delete':
        cart_item.delete()
    return redirect(request.META.get('HTTP_REFERER', 'personalCabin'))

def mobile(request):
    return render(request, 'auth/mobile_user.html')

@login_required(login_url='login')
def logout(request):
     auth.logout(request)
     return redirect('home')




