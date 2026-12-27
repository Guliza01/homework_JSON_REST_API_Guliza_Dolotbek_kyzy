from django.urls import path
from webapp.views import IndexView, get_token_view

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('get-token/', get_token_view, name='get_token'),
]