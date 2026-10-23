from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Bienvenue dans ecole_Manager")

def student_list(request):
    return HttpResponse("Liste des étudiants")

def student_detail(request, id):
    return HttpResponse(f"Détail de l'étudiant {id}")







