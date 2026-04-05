from django.http import HttpRequest
from django.shortcuts import render

from .models import Company, Building


def home(request: HttpRequest):
    companies = Company.objects.all()
    buildings = Building.objects.all()
    context = {
        'companies': companies,
        'buildings': buildings
    }
    return render(request, 'main/home.html', context)


def company_buildings(request, company_id):
    company = Company.objects.get(id=company_id)
    buildings = Building.objects.filter(company=company)

    context = {
        'company': company,
        'buildings': buildings
    }
    return render(request, 'main/home.html', context)


def building_detail(request, building_id: int):
    building = Building.objects.get(id=building_id)

    context = {
        'building': building
    }

    return render(request, 'main/home.html', context)