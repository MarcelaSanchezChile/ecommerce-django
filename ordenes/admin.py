from django.contrib import admin

# Register your models here.
from .models import Orden, ItemOrden

admin.site.register(Orden)
admin.site.register(ItemOrden)