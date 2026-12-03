from django.urls import path
from .views import *


urlpatterns = [
    path('home/<str:name>', home, name='homePage'),
    path('specialties/',ListSpecialtyView.as_view(),name='listeSpecialties'),
    path('specialties/<int:id>/',detailSpecialty,name='detailSpecialty'),
    path('specialties/create',AddSpecialtyView.as_view(),name='addSpecialty')
]
