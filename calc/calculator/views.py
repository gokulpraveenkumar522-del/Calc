from django.shortcuts import render


def calculator_home(request):
    return render(request, 'calc.html')
