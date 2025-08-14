import requests
from django.core.management.base import BaseCommand
from django.conf import settings
from myproject.models import ExchangeRate 

class Command(BaseCommand):
    
    def handle(self, *args, **options):
        api_key = settings.FASTFOREX_API_KEY
        base_currency = 'RUB'  
        url = f'https://api.fastforex.io/fetch-multi?from={base_currency}&to=USD,KZT,KGS,UZS&api_key={api_key}'
        try:
            response = requests.get(url)
            response.raise_for_status() 
            data = response.json()

            if data and data.get('results'):
                for currency_code, rate in data['results'].items():
                    ExchangeRate.objects.update_or_create(
                        currency=currency_code,
                        defaults={'rate': rate}
                    )
                self.stdout.write(self.style.SUCCESS('Successfully updated exchange rates'))
            else:
                self.stdout.write(self.style.ERROR('No rates received from API'))
        except requests.RequestException as e:
            self.stdout.write(self.style.ERROR(f'API request failed: {e}'))