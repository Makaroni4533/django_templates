from django.urls import path
from . import views

urlpatterns = [
    path('', views.ads_list),
    path('ads/', views.ads_list, name='ads'),
    path('ads/<int:pk>/edit/', views.edit_ad, name='edit_ad'),
]
