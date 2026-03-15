from django.urls import path

from . import views

urlpatterns = [
    path('', views.system_status, name='system_status'),
    path('guardar/', views.save_snapshot, name='save_snapshot'),
    path('historial/', views.snapshot_list, name='snapshot_list'),
    path('integrantes/', views.integrantes, name='integrantes'),
]
