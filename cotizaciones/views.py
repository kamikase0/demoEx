# cotizaciones/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response

from .models import Cliente, Cotizacion, ConfiguracionGeneral
from .serializers import (
    ClienteSerializer,
    CotizacionSerializer,
    ConfiguracionGeneralSerializer,
    CrearCotizacionSerializer  # Necesitarás crear este serializer
)


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class CotizacionViewSet(viewsets.ModelViewSet):
    queryset = Cotizacion.objects.all()
    serializer_class = CotizacionSerializer
    
    @action(detail=False, methods=['post'], url_path='crear_cotizacion')
    def crear_cotizacion(self, request):
        """
        Endpoint personalizado para crear cotizaciones
        URL: POST /api/cotizaciones/crear_cotizacion/
        """
        try:
            # Usa un serializer específico para creación
            serializer = CrearCotizacionSerializer(data=request.data)
            
            if serializer.is_valid():
                # Guarda la cotización
                cotizacion = serializer.save()
                
                # Retorna la respuesta con el serializador completo
                cotizacion_serializer = CotizacionSerializer(cotizacion)
                
                return Response({
                    'message': 'Cotización creada exitosamente',
                    'cotizacion_id': cotizacion.id,
                    'data': cotizacion_serializer.data
                }, status=status.HTTP_201_CREATED)
            
            return Response({
                'error': 'Datos inválidos',
                'detalles': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
            
        except Exception as e:
            return Response({
                'error': 'Error al crear cotización',
                'detalles': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ConfiguracionGeneralViewSet(viewsets.ModelViewSet):
    queryset = ConfiguracionGeneral.objects.all()
    serializer_class = ConfiguracionGeneralSerializer


@api_view(['GET'])
def obtener_tasa_binance_api(request):
    return Response({"tasa": 0})


# OPCIÓN ALTERNATIVA: Si prefieres un endpoint separado
@api_view(['POST'])
def crear_cotizacion_api(request):
    """
    Endpoint separado para crear cotizaciones
    URL: POST /api/crear_cotizacion/
    """
    from .serializers import CrearCotizacionSerializer
    
    try:
        serializer = CrearCotizacionSerializer(data=request.data)
        
        if serializer.is_valid():
            cotizacion = serializer.save()
            cotizacion_serializer = CotizacionSerializer(cotizacion)
            
            return Response({
                'message': 'Cotización creada exitosamente',
                'cotizacion_id': cotizacion.id,
                'data': cotizacion_serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            'error': 'Datos inválidos',
            'detalles': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({
            'error': 'Error al crear cotización',
            'detalles': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)