from django.db import models

GENRE =  [ 
    ('ujas', "Ujas"),
    ('fantastik', "Fantastik"),
    ("darama", "Drama"),
    ("melodarama", "Melodrama"),
    ("Romantik", "Romantik")
]

class Movie(models.Model):
    name = models.CharField(max_length=100)
    genre = models.CharField(choices=GENRE)
    year = models.PositiveIntegerField()
    director = models.CharField(max_length=30)
    
    
    def __str__(self):
        return [{self.name} - {self.genre}]
 