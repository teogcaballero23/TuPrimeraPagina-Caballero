from django.contrib import admin
from django.urls import path
from blog_auto import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', views.inicio, name="Inicio"),
    path('agregar-autor/', views.agregar_autor, name="AgregarAutor"),
    path('agregar-vehiculo/', views.agregar_vehiculo, name="AgregarVehiculo"),
    path('agregar-articulo/', views.agregar_articulo, name="AgregarArticulo"),
    path('buscar-vehiculo/', views.buscar_vehiculo, name="BuscarVehiculo"),
]