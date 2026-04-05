from django.contrib import admin
from django.urls import path

from .views import home, building_detail, company_buildings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('company/<int:company_id>/', company_buildings, name='company_detail'),
    path('building/<int:building_id>/', building_detail, name='building_detail')

]