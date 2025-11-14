from .models import Movie
from .serialaserz import MovieSerialazer
from rest_framework.filters import SearchFilter
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

from rest_framework.viewsets import ModelViewSet


class MovieModelViewSet(ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerialazer
    filter_backends = [SearchFilter]
    search_fields = ["name"]
    
    def get_queryset(self):
        queryset = super().get_queryset()


        genre = self.request.query_params.get('genre')
        year = self.request.query_params.get('year')
        director = self.request.query_params.get('director')


        if genre:
            queryset = queryset.filter(genre__icontains = genre)
        if year:
            queryset = queryset.filter(year__icontains = year)
        if director:
            queryset = queryset.filter(director__icontains = director)

        return queryset
    
    
    


