from django.urls import path
from .views import CreateProductView, ListProductView


app_name ='product'


urlpatterns = [
    path('create/', CreateProductView.as_view(), name='create'),
    path('list/', ListProductView.as_view(), name='list'),
]