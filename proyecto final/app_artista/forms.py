from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'precio', 'talla', 'color', 'foto', 'categoria', 'descripcion', 'estado']