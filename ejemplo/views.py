from django.http import HttpResponse
from rest_framework.views import APIView

# Create your views here.


class ClassEjemplo(APIView):

    def get(self, request):
        return HttpResponse(f"Metodo GET | id={request.GET.get('id', None)} | slug={request.GET.get('slug')}")

    def post(self, request):
        return HttpResponse("Metodo POST")


class ClassEjemploParametros(APIView):

    def get(self, request, id):
        return HttpResponse(f"Metodo GET | parametro={id}")

    def put(self, request, id):
        return HttpResponse(f"Metodo PUT | parametro={id}")

    def delete(self, request, id):
        return HttpResponse(f"Metodo DELETE | parametro={id}")