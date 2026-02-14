import requests
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from phone_shop.models import Phone

class Command(BaseCommand):
    def handle(self, *args, **options):
        url = 'https://raw.githubusercontent.com/netology-code/dj-homeworks/video/2.1-databases/work_with_database/phones.csv'
        
        response = requests.get(url)
        lines = response.text.strip().splitlines()
        
        # Пропускаем заголовок
        for line in lines[1:]:
            if not line.strip():
                continue
                
            values = line.split(';')
            Phone.objects.create(
                id=int(values[0]),
                name=values[1],
                image=values[2],
                price=float(values[3]),
                release_date=values[4],
                lte_exists=values[5].lower() == 'true',
                slug=slugify(values[1])
            )
