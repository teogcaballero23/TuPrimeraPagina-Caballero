from django.shortcuts import render
from .models import Autor, Vehiculo, Articulo
from .forms import AutorForm, VehiculoForm, ArticuloForm, BuscarVehiculoForm

def inicio(request):
    return render(request, "blog_auto/inicio.html")

def agregar_autor(request):
    if request.method == "POST": 
        mi_formulario = AutorForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            autor_nuevo = Autor(nombre=info["nombre"], apellido=info["apellido"], profesion=info["profesion"])
            autor_nuevo.save() 
            return render(request, "blog_auto/inicio.html")
    else:
        mi_formulario = AutorForm() 

    return render(request, "blog_auto/agregar_autor.html", {"mi_formulario": mi_formulario})

def agregar_vehiculo(request):
    if request.method == "POST":
        mi_formulario = VehiculoForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            vehiculo_nuevo = Vehiculo(marca=info["marca"], modelo=info["modelo"], anio=info["anio"])
            vehiculo_nuevo.save()
            return render(request, "blog_auto/inicio.html")
    else:
        mi_formulario = VehiculoForm()

    return render(request, "blog_auto/agregar_vehiculo.html", {"mi_formulario": mi_formulario})

def agregar_articulo(request):
    if request.method == "POST":
        mi_formulario = ArticuloForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            articulo_nuevo = Articulo(titulo=info["titulo"], contenido=info["contenido"], fecha_publicacion=info["fecha_publicacion"])
            articulo_nuevo.save()
            return render(request, "blog_auto/inicio.html")
    else:
        mi_formulario = ArticuloForm()

    return render(request, "blog_auto/agregar_articulo.html", {"mi_formulario": mi_formulario})

def buscar_vehiculo(request):
    if request.method == "GET" and "criterio" in request.GET:
        mi_formulario = BuscarVehiculoForm(request.GET)
        if mi_formulario.is_valid():
            criterio = mi_formulario.cleaned_data["criterio"]
            vehiculos_encontrados = Vehiculo.objects.filter(marca__icontains=criterio) 
            return render(request, "blog_auto/resultados_busqueda.html", {"vehiculos": vehiculos_encontrados, "criterio": criterio})
    else:
        mi_formulario = BuscarVehiculoForm()

    return render(request, "blog_auto/buscar_vehiculo.html", {"mi_formulario": mi_formulario})