from django.shortcuts import render
from django.http import HttpResponse
from .models import Speciality
from django.views.generic import ListView, CreateView


# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name} !!!")

#def listSpecialities(request):
#    liste=Speciality.objects.all()
#    return render(request, "accounts/liste.html",{'specialities':liste})

class ListSpecialityView(ListView):
    model = Speciality
    template_name = "accounts/liste.html"
    context_object_name = "Specialities"

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = "accounts/form.html"
    fields = '__all__'
    success_url= reverse_lazy('listeSpecialites')

def detailSpeciality(req, id):
    try:
        speciality = Speciality.objects.get(pk=id)
        liste_docs = speciality.doctors.all()
    except Speciality.DoesNotExist:
        return Http404("this speciality does not exist")

    return render(req, "accounts/details_speciality.html",{'spec':speciality,'doctors':liste_docs})
