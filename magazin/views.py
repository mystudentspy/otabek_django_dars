from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.views import View
from .models import Mahsulot, Sotuvchi, Oluvchi
from .forms import OluvchiForm, SotuvchiForm, Mahsulotform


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
class CreateMahsulotView(View):
    def get(self, request):
        form = Mahsulotform()
        return render(
            request,
            'mahsulot/create_mahsulot.html',
            {
                "form": form,
            }
        )
    def post(self, request):
        form = Mahsulotform(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('mahsulotlar')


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
class CreateSotuvchiView(View):
    def get(self, request):
        form = SotuvchiForm()
        return render(
            request,
            'sotuvchi/create_sotuvchi.html',
            {
                "form": form,
            }
        )
    def post(self, request):
        form = SotuvchiForm(request.POST, request.FILES)
        print(form.is_valid())
        if form.is_valid():
            form.save()
        return redirect('sotuvchilar')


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
class CreateOluvchiView(View):
    def get(self, request):
        form = OluvchiForm()
        return render(
            request,
            'oluvchi/create_oluvchi.html',
            {
                "form": form,
            }
        )
    def post(self, request):
        form = OluvchiForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('oluvchilar')
        return render(
            request,
            'oluvchi/create_oluvchi.html',
            {
                "form": form,
            }
        )
class DeleteMasulotView(View):
    def get(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        return render(
            request,
            'mahsulot/delete_mahsulot.html',
            {
                'mahsulot': mahsulot,
            }
        )
    def post(self, request, pk):
        masulot = get_object_or_404(Mahsulot, pk=pk)
        masulot.delete()
        return redirect('mahsulotlar')



class DeleteOluvchiView(View):
    def get(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        return render(
            request,
            'oluvchi/delete_oluvchi.html',
            {
                'oluvchi': oluvchi,
            }
        )
    def post(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        oluvchi.delete()
        return redirect('oluvchilar')


class DeleteSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        return render(
            request,
            'sotuvchi/delete_sotuvchi.html',
            {
                'sotuvchi': sotuvchi,
            }
        )
    def post(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        sotuvchi.delete()
        return redirect('sotuvchilar')

class UpdateOluvchiView(View):
    def get(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        form = OluvchiForm(instance=oluvchi)
        return render(
            request,
            'oluvchi/update_oluvchi.html',
            {
                'form': form,
                'oluvchi': oluvchi,
            }
        )

    def post(self, request, pk):
        oluvchi = get_object_or_404(Oluvchi, pk=pk)
        form = OluvchiForm(request.POST, request.FILES, instance=oluvchi)
        if form.is_valid():
            form.save()
            return redirect("oluvchilar")

class UpdateMahsulotView(View):
    def get(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        form = Mahsulotform(instance=mahsulot)
        return render(
            request,
            'mahsulot/update_mahsulot.html',
            {
                'form':form,
                'mahsulot': mahsulot,
            }
        )

    def post(self, request, pk):
        mahsulot = get_object_or_404(Mahsulot, pk=pk)
        form = Mahsulotform(request.POST, request.FILES, instance=mahsulot)
        if form.is_valid():
            form.save()
            return redirect("mahsulotlar")


class UpdateSotuvchiView(View):
    def get(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        form = SotuvchiForm(instance=sotuvchi)
        return render(
            request,
            'sotuvchi/update_sotuvchi.html',
            {
                'form': form,
                'sotuvchi': sotuvchi,
            }
        )

    def post(self, request, pk):
        sotuvchi = get_object_or_404(Sotuvchi, pk=pk)
        form = SotuvchiForm(
            request.POST,
            request.FILES,
            instance=sotuvchi
        )
        if form.is_valid():
            form.save()
            return redirect("sotuvchilar")

        return render(
            request,
            'sotuvchi/update_sotuvchi.html',
            {
                'form': form,
                'sotuvchi': sotuvchi,
            }
        )
