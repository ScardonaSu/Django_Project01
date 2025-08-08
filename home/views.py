from django.http import HttpResponse


def home_inicio(request):
    return HttpResponse('Hola desde Django')