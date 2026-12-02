from django.shortcuts import render
from django.views import View
from .models import Mahsulot, Sotuvchi, Oluvchi


class HomeView(View):
    def get(self, request):
        return render(
            request,
            'home.html'
        )

class MahsulotView(View):
    def get(self, request):
        mahsulotlar = Mahsulot.objects.all()
        return render(
            request,
            'mahsulot/mahsulotlar.html',
            {
                "mahsulotlar": mahsulotlar,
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
class DetailStudentView(View):
    def get(self, request, pk):
        student = Student.objects.get(pk=pk)
        return render(
            request,
            'student/detail_student.html',
            {
                'student': student,
            }
        )

class SotuvchiView(View):
    def get(self, request):
        sotuvchilar = Sotuvchi.objects.all()
        return render(
            request,
            'sotuvchi/sotuvchilar.html',
            {
                "sotuvchilar": sotuvchilar,
            }
        )


class OluvchiView(View):
    def get(self, request):
        oluvchilar = Oluvchi.objects.all()
        return render(
            request,
            'oluvchi/oluvchilar.html',
            {
                "oluvchilar": oluvchilar,
            }
        )
