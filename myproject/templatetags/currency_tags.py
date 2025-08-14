from django import template
from myproject.models import ExchangeRate

register = template.Library()

@register.filter
def convert_currency(price, currency_code):
    if currency_code == 'RUB':
        return price
    
    try:
        exchange_rate = ExchangeRate.objects.get(currency=currency_code)             
        converted_price = price * exchange_rate.rate
        return round(converted_price, 2)
        
    except ExchangeRate.DoesNotExist:
        return price
    except (TypeError, ValueError):
        return price