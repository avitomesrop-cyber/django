def currency_context(request):
    return {'current_currency': request.session.get('currency', 'RUB')}