
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema

from .models import ProductModel
from .services import create_product, get_all_products
from .serializer import CreateProductModelSerializer, UpdateProductModelSerializer, ListProductModelSerializers



class CreateProductView(APIView):

    @extend_schema(
        summary="Criar produto",
        description="Cria um novo produto",
        request=CreateProductModelSerializer,
        responses={
            201: ListProductModelSerializers,
            400: {"detail": "Dados inválidos"},
        }
    )
    def post(self, request):

        serializer = CreateProductModelSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response( serializer.errors, status=status.HTTP_400_BAD_REQUEST )
        try:
            product = create_product(validated_data=serializer.validated_data)
        except ValueError as e:
            return Response( {"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST )
        return Response(
            CreateProductModelSerializer(product).data,
            status=status.HTTP_201_CREATED,
        )


class ListProductView(APIView):
    @extend_schema(
        summary="Listar produtos",
        description="Retorna a lista de produtos cadastrados",
        responses={
            200: ListProductModelSerializers(many=True),
            400: {"detail": "Erro ao listar produtos"},
        }
    )
    def get(self, request):
        
        products = get_all_products()
        serializer = ListProductModelSerializers(products, many=True)
        return Response(
            {
                "count": len(serializer.data),
                "results": serializer.data
            },
            status=status.HTTP_200_OK
        )
