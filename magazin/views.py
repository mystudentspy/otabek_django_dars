from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Mahsulot, Sotuvchi, Oluvchi
from .forms import OluvchForm


class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html'
        )

class MahsulotView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            mahsulotlar = Mahsulot.objects.filter(
                Q(nom__icontains=search) |
                Q(rang__icontains=search) |
                Q(oluvchi__ism__icontains=search)
            )
        else:
            mahsulotlar = Mahsulot.objects.all()
        return render(
            request,
            'mahsulot/mahsulotlar.html',
            {
                "mahsulotlar": mahsulotlar,
                "search": search,
            }
        )
class DetailMahsulotView(View):
    def get(self, request, pk):
        mahsulot = Mahsulot.objects.get(pk=pk)
        return render(
            request,
            'mahsulot/detail_mahsulot.html',
            {
                "mahsulot": mahsulot,
            }
        )


class SotuvchiView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            sotuvchilar = Sotuvchi.objects.filter(
                Q(ism__icontains=search) |
                Q(familya__icontains=search)
            )
        else:
            sotuvchilar = Sotuvchi.objects.all()
        return render(
            request,
            'sotuvchi/sotuvchilar.html',
            {
                "sotuvchilar": sotuvchilar,
                "search": search,
            }
        )
class DetailSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = Sotuvchi.objects.get(pk=pk)
        return render(
            request,
            'sotuvchi/detail_sotuvchi.html',
            {
                'sotuvchi': sotuvchi,
            }
        )

class OluvchiView(View):
    def get(self, request):
        search = request.GET.get('search', '')
        if search:
            oluvchilar = Oluvchi.objects.filter(
                Q(ism__icontains=search)
            )
        else:
            oluvchilar = Oluvchi.objects.all()
        return render(
            request,
            'oluvchi/oluvchilar.html',
            {
                "oluvchilar": oluvchilar,
                "search": search,
            }
        )
class DetailOluvchiView(View):
    def get(self, request, pk):
        oluvchi = Oluvchi.objects.get(pk=pk)
        return render(
            request,
            'oluvchi/detail_oluvchi.html',
            {
                'oluvchi': oluvchi,
            }
        )