from django.db import models

class Location(models.Model):
    street = models.CharField(max_length=56)
    city = models.CharField(max_length=32)
    state = models.CharField(max_length=32)
    
    def __str__(self):
        return f'{self.street}, {self.city}, {self.state}'
