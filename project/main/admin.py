from django.contrib import admin

from .models import Building, Company

admin.site.register(Company)
admin.site.register(Building)