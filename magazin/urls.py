from django.urls import path
from .views import (
    HomeView,
    MahsulotView,
    MahsulotView, DetailMahsulotView,
    SotuvchiView,
    OluvchiView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('mahsulotlar/', MahsulotView.as_view(), name='mahsulotlar'),
    path('mahsulotlar/<int:pk>/', DetailMahsulotView.as_view(), name='detail_mahsulot'),
    path('sotuvchilar/', SotuvchiView.as_view(), name='sotuvchilar'),
    path('oluvchilar/', OluvchiView.as_view(), name='oluvchilar'),
]