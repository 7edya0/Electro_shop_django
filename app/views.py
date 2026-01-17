import asyncio

from aiohttp.web_routedef import post
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView, ListView
from app.models import Shop,Category
from app.form import CreateContact
# from bot import send_telegram_message


# Create your views here.

class IndexView(TemplateView):
    template_name = 'index.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["products"] = Shop.objects.all()

        return context

class ShopView(ListView):
    template_name = 'shop.html'
    paginate_by = 9
    context_object_name = 'shops'
    model = Shop

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_query"] = self.request.GET.get("q" , "")

        return context

    def get_queryset(self):
        queryset = Shop.objects.all()
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(name__icontains=q)
            )
        return queryset


class FourView(TemplateView):
    template_name = '404.html'

class CartView(TemplateView):
    template_name = 'cart.html'

class CheackoutView(TemplateView):
    template_name = 'cheackout.html'


class SingleView(TemplateView):
    template_name = 'single.html'

class ContactView(CreateView):
    template_name = 'contact.html'
    form_class = CreateContact
    success_url = reverse_lazy('index')

    def form_valid(self, form):
        form.save()
        return super().form_valid(form)


# class ContactView(TemplateView):
#     template_name = 'contact.html'
#
#     def post(self, request, *args, **kwargs):
#         name = request.POST.get("name")
#         email = request.POST.get("email")
#         subject = request.POST.get("subject")
#         subject1 = request.POST.get("phone")
#         message = request.POST.get("message")
#         message1 = request.POST.get("your_project")
#
#
#         telegram_text = f"""
# Yangi Contact xabar!
# Ism: {name}
# Email: {email}
# Phone: {subject1}
# Project: {message1}
# Subject: {subject}
# Message: {message}
# """
#
#         try:
#             asyncio.run(send_telegram_message(telegram_text))
#             success = "Yuborildi"
#         except Exception as e:
#             print("Xato")


class BestsellerView(TemplateView):
    template_name = 'bestseller.html'