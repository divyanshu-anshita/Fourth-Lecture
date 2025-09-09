from core.models import Restaurant,Rating,Sale
from django.utils import timezone
from django.db import connection
from django.contrib.auth.models import User
from pprint import pprint
from datetime import datetime
def run():
    #restaurant = Restaurant.objects.first()
    #print(restaurant.name)

    #restaurant.name = 'New Restaurant Name'
    #restaurant.save()

    #print(connection.queries)

    #restaurant = Restaurant.objects.first()
    #print(restaurant.name)

    #restaurant.name = 'New Restaurant Name'
    #restaurant.save(update_fields=['name'])

    #print(connection.queries)

    #restaurant = Restaurant()
    #restaurant.name = "My Italian Restaurant"
    #restaurant.date_opened = timezone.now()
    #restaurant.restaurant_type = Restaurant.TypeChoices.ITALIAN
    #restaurant.latitude = 50.2
    #restaurant.longitude = 50.2
    #restaurant.save()

    #restaurants = Restaurant.objects.filter(name__startswith='P')
    #print(restaurants)

    #restaurant = Restaurant.objects.first()
    #print(restaurant.pk)

    #print(restaurant.ratings.all())
    

    #print(connection.queries)

    #restaurant = Restaurant.objects.first()
    
    #print(restaurant.delete())
    

    #print(connection.queries)

    Restaurant.objects.all().delete()
    print(connection.queries)

