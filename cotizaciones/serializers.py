# cotizaciones/serializers.py
from rest_framework import serializers
from .models import Cliente, Cotizacion, ConfiguracionGeneral


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class CotizacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cotizacion
        fields = '__all__'


class CrearCotizacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cotizacion
        fields = '__all__'  # O especifica los campos que necesitas
        
    def create(self, validated_data):
        # Puedes agregar lógica personalizada aquí si es necesario
        # Por ejemplo, calcular automáticamente algunos campos
        
        # Ejemplo: Calcular total si no se proporciona
        if 'cantidad' in validated_data and 'precio_unitario' in validated_data:
            cantidad = validated_data.get('cantidad', 0)
            precio = validated_data.get('precio_unitario', 0)
            validated_data['subtotal'] = cantidad * precio
            
            # Calcular IVA si es necesario
            if 'iva' not in validated_data:
                validated_data['iva'] = validated_data['subtotal'] * 0.16  # 16% de IVA
            
            # Calcular total
            validated_data['total'] = validated_data['subtotal'] + validated_data['iva']
        
        return Cotizacion.objects.create(**validated_data)


class ConfiguracionGeneralSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfiguracionGeneral
        fields = '__all__'