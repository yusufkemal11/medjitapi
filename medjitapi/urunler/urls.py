from django.urls import path
from . import views

urlpatterns = [
    path('', views.UrunListCreateView.as_view(), name='urun-list-create'),
    path('<int:pk>/', views.UrunRetrieveUpdateDestroyView.as_view(), name='urun-detail'),
]
