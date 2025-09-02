from django.urls import path
from . import views

urlpatterns = [
    path('montar_pc', views.pc_build, name='pc_build'),
    path('montar_pc_pecas', views.pecas, name='pc_build_pecas')
]