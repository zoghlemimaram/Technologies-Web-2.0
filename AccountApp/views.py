from django.shortcuts import render
from django.http import HttpResponse, Http404
from .models import Specialty
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy


# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name} !!!")

#def listespecialties(request):
#    liste=Specialty.objects.all()
#    return render(request, "accounts/liste.html",{'specialties':liste})

class ListSpecialtyView(ListView):
    model = Specialty
    template_name = "accounts/liste.html"
    context_object_name = "specialties"

class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = "accounts/form.html"
    fields = '__all__'
    success_url = reverse_lazy('listeSpecialties')

def detailSpecialty(req, id):
    try:
        specialty = Specialty.objects.get(pk=id)
        liste_docs = specialty.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("This specialty does not exist")

    return render(req, "accounts/detail_specialty.html",{'spec':specialty,'doctors':liste_docs})
