from django.urls import path 
from .views import category
urlpatterns = [
    path('item/', category, name='category' )
]