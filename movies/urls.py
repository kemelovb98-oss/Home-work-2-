from django.urls import path
from . import views # ВОТ ЭТА СТРОКА ОЧЕНЬ ВАЖНА

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
]
