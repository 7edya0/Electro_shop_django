"""
URL configuration for root project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.conf.urls import static
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static

from app.views import IndexView,BestsellerView,ContactView,CartView,FourView,ShopView,SingleView,CheackoutView
from root import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('bestseller/', BestsellerView.as_view(), name='bestseller'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('cart/', CartView.as_view(), name='cart'),
    path('404/', FourView.as_view(), name='404'),
    path('shop/', ShopView.as_view(), name='shop'),
    path('cheackout/', CheackoutView.as_view(), name='cheackout'),
    path('single/', SingleView.as_view(), name='single'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
