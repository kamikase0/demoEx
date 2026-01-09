from django.contrib import admin
from .models import Cliente, Cotizacion, ConfiguracionGeneral

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'ci_cliente', 'celular_cliente', 'fecha_creacion']
    search_fields = ['nombre', 'ci_cliente', 'celular_cliente']
    list_filter = ['fecha_creacion']

@admin.register(Cotizacion)
class CotizacionAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'usuario', 'monto_bolivianos', 'monto_usdt', 'estado', 'fecha_creacion']
    list_filter = ['estado', 'fecha_creacion', 'usuario']
    search_fields = ['cliente__nombre', 'cliente__ci_cliente']
    readonly_fields = ['tasa_final', 'monto_usdt', 'fecha_creacion', 'fecha_actualizacion']

@admin.register(ConfiguracionGeneral)
class ConfiguracionGeneralAdmin(admin.ModelAdmin):
    list_display = ['porcentaje_ganancia_default', 'usar_tasa_manual', 'tasa_manual', 'fecha_actualizacion']
