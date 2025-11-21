from django.shortcuts import render
from cars.models import Car

# trazendo todos os carros = cars = Car.objects.all()
# filtrando por uma maraca de carros com o id de relacionamento cars com brand = cars = Car.objects.filter(brand=2)
# filtrando por marca com relacionamento entre a tabela car e brand, usando texto = cars = Car.objects.filter(brand__name='Fiat')
# Filtrando por nome de carro com a coluna model = ars = Car.objects.filter(model='Uno')
# filtrando por modelo do carro que contem uma string qualquer = cars = Car.objects.filter(model__contains='Mini')

def cars_view(request):
    search = request.GET.get('search')
    cars = Car.objects.all().order_by('model')
    
    if search:
        cars = Car.objects.filter(model__icontains=search)
    
    
    return render(
        request,
        'cars.html',
        {'cars': cars}
        )


