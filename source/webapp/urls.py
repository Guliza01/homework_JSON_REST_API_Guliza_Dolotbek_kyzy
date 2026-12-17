from webapp.views import add_view, multiply_view, subtract_view, divide_view
from django.urls import path

urlpatterns = [
    path('add/', add_view),
    path('multiply/', multiply_view),
    path('divide/', divide_view),
    path('subtract/', subtract_view),
]