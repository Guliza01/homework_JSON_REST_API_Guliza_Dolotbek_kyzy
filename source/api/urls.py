from api.views import add_view, multiply_view, subtract_view, divide_view
from django.urls import path

urlpatterns = [
    path('add/', add_view, name='add'),
    path('multiply/', multiply_view, name='multiply'),
    path('divide/', divide_view, name='divide'),
    path('subtract/', subtract_view, name='subtract'),
]