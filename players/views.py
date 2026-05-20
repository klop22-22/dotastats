import requests
from django.shortcuts import render


def player_search(request):
    return render(request, 'players/search.html')


def player_games(request):
    match_id = request.GET.get('match_id')
    url = f"https://api.opendota.com/api/matches/{match_id}"
    response = requests.get(url).json()
    context = {
        'data': response,
    }
    return render(request, 'players/games.html', context)
