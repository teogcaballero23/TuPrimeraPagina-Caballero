from django import forms

class AutorForm(forms.Form):
    nombre = forms.CharField(max_length=50)
    apellido = forms.CharField(max_length=50)
    profesion = forms.CharField(max_length=100)

class VehiculoForm(forms.Form):
    marca = forms.CharField(max_length=50)
    modelo = forms.CharField(max_length=50)
    anio = forms.IntegerField()

class ArticuloForm(forms.Form):
    titulo = forms.CharField(max_length=100)

    contenido = forms.CharField(widget=forms.Textarea)
    fecha_publicacion = forms.DateField(help_text="Formato: AAAA-MM-DD")

class BuscarVehiculoForm(forms.Form):
    criterio = forms.CharField(max_length=50, label="Buscar Marca o Modelo")