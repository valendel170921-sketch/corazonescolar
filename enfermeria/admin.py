from django.contrib import admin
from .models import Estudiante, VisitaEnfermeria, ItemInventario, PerfilEnfermera

@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ['nombre_completo', 'grado', 'edad', 'tarjeta_identidad']
    search_fields = ['nombre_completo', 'tarjeta_identidad']
    list_filter = ['grado']

@admin.register(VisitaEnfermeria)
class VisitaAdmin(admin.ModelAdmin):
    list_display = ['estudiante', 'fecha', 'hora', 'motivo', 'estado']
    list_filter = ['estado', 'fecha']
    search_fields = ['estudiante__nombre_completo', 'motivo']

@admin.register(ItemInventario)
class InventarioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'categoria', 'cantidad_actual', 'cantidad_minima', 'stock_bajo']
    list_filter = ['categoria']

@admin.register(PerfilEnfermera)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ['user', 'telefono', 'institucion']
