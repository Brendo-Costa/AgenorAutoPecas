from rest_framework import serializers
from .models import ProductModel




class ListProductModelSerializers(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    created_in = serializers.DateTimeField()


class CreateProductModelSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    created_in = serializers.DateTimeField(read_only=True)
    updated_in = serializers.DateTimeField(read_only=True)
    active = serializers.BooleanField()

    def create(self, validated_data):
        return ProductModel.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.save()
        return instance


class UpdateProductModelSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=255)
    description = serializers.CharField()
    created_in = serializers.DateTimeField(read_only=True)
    updated_in = serializers.DateTimeField(read_only=True)
    active = serializers.BooleanField()

    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.save()
        return instance


