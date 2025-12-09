from django.shortcuts import render, get_object_or_404
from .models import Movie, Genre, Actor, Director, Review

def movie_list(request):
    movies = Movie.objects.all()
    
    genres = Genre.objects.all()
    
    selected_genre = request.GET.get('genre')
    
    if selected_genre:
        movies = movies.filter(genres__id=selected_genre)
    
    context = {
        'movies': movies,
        'genres': genres,
        'selected_genre': selected_genre,
    }
    
    return render(request, 'movie_list.html', context)

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    
    genres = movie.genres.all()
    actors = movie.actors.all()
    directors = [movie.director] if movie.director else []
    reviews = movie.reviews.all()
    
    context = {
        'movie': movie,
        'genres': genres,
        'actors': actors,
        'directors': directors,
        'reviews': reviews,
    }
    
    return render(request, 'movie_detail.html', context)

def actor_detail(request, actor_id):
    actor = get_object_or_404(Actor, id=actor_id)
    movies = actor.movies.all()
    
    context = {
        'actor': actor,
        'movies': movies,
    }
    return render(request, 'actor_detail.html', context)

def director_detail(request, director_id):
    director = get_object_or_404(Director, id=director_id)
    movies = director.movies.all()
    
    context = {
        'director': director,
        'movies': movies,
    }
    return render(request, 'director_detail.html', context)