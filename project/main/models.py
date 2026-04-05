from django.db import models


class Company(models.Model):
    company_name = models.CharField(max_length=150)
    office_address = models.CharField(max_length=100)
    contact_info = models.CharField(max_length=50, verbose_name="Aloqa (Tel/Email)")
    experience_years = models.PositiveIntegerField(verbose_name="Tajribasi (yil)")

    def __str__(self):
        return f'{self.company_name}'


class Building(models.Model):
    building_name = models.CharField(max_length=150)
    construction_address = models.CharField(max_length=100)
    floors = models.PositiveIntegerField()
    status = models.BooleanField(verbose_name="Quriloqda", default=True)
    is_finished = models.BooleanField(default=False, verbose_name="Bitgan")
    is_for_sale = models.BooleanField(default=False, verbose_name="Sotuvda")
    image = models.ImageField(upload_to='image/', null=True, blank=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.building_name}'
