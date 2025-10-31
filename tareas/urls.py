from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name='home'),
    path('lista_tareas/', lista_tareas, name='lista_tareas'),
    path('detalles/<str:titulo>/', detalle_tarea, name='detalle_tarea'),
    path('agregar/', agregar_tarea, name='agregar_tarea'),
    path('eliminar/<str:titulo>/', eliminar_tarea, name='eliminar_tarea'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout')
]