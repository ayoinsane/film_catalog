from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=50, verbose_name='Название жанра', unique=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'


class Actor(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя актера')
    birth_date = models.DateField(verbose_name='Дата рождения', null=True, blank=True)
    biography = models.TextField(verbose_name='Биография', blank=True)
    photo_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='Фото актера')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Актер'
        verbose_name_plural = 'Актеры'


class Director(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя режиссера')
    birth_date = models.DateField(verbose_name='Дата рождения', null=True, blank=True)
    biography = models.TextField(verbose_name='Биография', blank=True)
    photo_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='Фото режиссера')
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Режиссер'
        verbose_name_plural = 'Режиссеры'


class Movie(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    year = models.IntegerField(verbose_name='Год выпуска')
    duration = models.IntegerField(verbose_name='Длительность (мин)', null=True, blank=True)
    rating = models.FloatField(verbose_name='Рейтинг', null=True, blank=True, default=0)
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='Ссылка на постер')
    
    genres = models.ManyToManyField(Genre, verbose_name='Жанры', related_name='movies')
    actors = models.ManyToManyField(Actor, verbose_name='Актеры', related_name='movies')
    director = models.ForeignKey(Director, on_delete=models.SET_NULL, null=True, blank=True, 
                                verbose_name='Режиссер', related_name='movies')
    
    def __str__(self):
        return f"{self.title} ({self.year})"
    
    class Meta:
        verbose_name = 'Фильм'
        verbose_name_plural = 'Фильмы'


class Review(models.Model):
    RATING_CHOICES = [
        (1, '1 звезда'),
        (2, '2 звезды'),
        (3, '3 звезды'),
        (4, '4 звезды'),
        (5, '5 звезд'),
    ]
    
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, verbose_name='Фильм', 
                             related_name='reviews')
    author_name = models.CharField(max_length=100, verbose_name='Имя автора',  default='Аноним')
    text = models.TextField(verbose_name='Текст отзыва')
    rating = models.IntegerField(choices=RATING_CHOICES, verbose_name='Оценка')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    
    def __str__(self):
        return f"Отзыв от {self.author_name} на {self.movie.title}"
    
    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'