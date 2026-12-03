from django.urls import path
from .views import *


urlpatterns = [
    path('home/<str:name>', home, name='homePage'),
    path('specialities/',ListSpecialityView.as_view(),name='listeSpecialites'),
    path('specialities/<int:id>/',detailSpeciality,name='detailSpeciality'),
    path('specialities/create',AddSpecialityView.as_view(),name='addSpeciality')
]
