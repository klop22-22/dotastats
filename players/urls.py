from django.urls import path
from . import views


app_name = 'players'


urlpatterns = [
    path('', views.player_search, name = 'player_search'),
    path('games/', views.player_games, name = 'player_games'),
]