from django.contrib import admin
from django.urls import path, include  # AJOUTE include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('evenements.urls')),  # AJOUTE CETTE LIGNE
]