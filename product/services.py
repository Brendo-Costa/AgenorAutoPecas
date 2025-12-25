from .models import ProductModel




def create_product(*, validated_data):
    """
    Regra de negócio para criação de produto
    """
    # Exemplo de regra de negócio
    if ProductModel.objects.filter(name=validated_data['name']).exists():
        raise ValueError("Produto com esse nome já existe")

    product = ProductModel.objects.create(**validated_data)
    return product


def update_product(*, instance, validated_data):
    for field, value in validated_data.items():
        setattr(instance, field, value)

    instance.save()
    return instance


def get_all_products():
    """
    Retorna todos os produtos ordenados por data de criação
    """
    return ProductModel.objects.all().order_by('-created_in')