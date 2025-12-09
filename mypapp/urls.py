from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('actor/<int:actor_id>/', views.actor_detail, name='actor_detail'),
    path('director/<int:director_id>/', views.director_detail, name='director_detail'),
]