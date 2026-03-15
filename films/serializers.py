from rest_framework import serializers
from .models import Film, Director

class DirectorSerializaer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = 'id fio'.split()



class FilmDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Film
        fields = '__all__'


class FilmListSerializer(serializers.ModelSerializer):
    director = DirectorSerializaer(many=False)
    genres = serializers.SerializerMethodField()
    class Meta:
        model = Film
        fields = 'director genres id title rating review'.split()
        depth = 1


    def get_genres(self, film):   
        return film.genres_name()
    

