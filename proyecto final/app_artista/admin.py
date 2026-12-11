from django.contrib import admin
from .models import Producto, Categoria

admin.site.register(Producto)
admin.site.register(Categoria)

from django.contrib.auth.models import Group
admin.site.unregister(Group)