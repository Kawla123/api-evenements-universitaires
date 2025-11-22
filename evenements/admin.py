from django.contrib import admin
from .models import Departement, Evenement, Etudiant, Inscription

admin.site.register(Departement)
admin.site.register(Evenement)
admin.site.register(Etudiant)
admin.site.register(Inscription)