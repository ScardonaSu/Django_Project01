from django.urls import path
from .views import ClassEjemplo, ClassEjemploParametros

urlpatterns = [
    path('ejemplo', ClassEjemplo.as_view()),
    path('ejemplo/<int:id>', ClassEjemploParametros.as_view())

]
