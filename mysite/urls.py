"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myproject import views
from myproject.views import *
from django.views.static import serve as mediaserve


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('dilivery/', dilivery, name = 'dilivery'),
    path('favorite/', favorite,  name = 'favorite'),
    path('buscet/', buscet,  name = 'buscet'),
    path('register', register, name='register'),
    path('login', login, name='login'),
    path('personalCabin', personalCabin, name = 'personalCabin'),
    path('personalCabin/dilivery/', personalCabinDilivery, name ='user_dilivery'),
    path('personalCabin/favorite/', personalCabinFavorite, name='user_favorite'),
    path('personalCabin/Buscet/', personalCabinBuscet, name='user_buscet'),
    path('logout', logout, name='logout'),
    path('cart/update/', views.cart_update, name='cart_update'),
    path('personalCabin/Buscet/place_order/', views.place_order, name='place_order'),
    path('personalCabin/dilivery/receive_order/<int:order_id>/', views.receive_order, name='receive_order'),
    path('favorite/update/', views.favorite_update, name='favorite_update'),
    path('personalCabin/mobile', views.mobile, name = 'mobile'),
    path('set_currency/', views.set_currency, name='set_currency')
    
]


