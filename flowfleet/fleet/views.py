from django.shortcuts import render
from django.urls import path
from . import views
from .models import Vehicule
from .forms import VehiculeForm

def dashboard(request):
    return render(request, 'dashboard.html')

def login_view(request):
    return render(request, 'login.html')

def logout_view(request):
    return render(request, 'logout.html')

def vehicule_list(request):
    return render(request, 'vehicule_list.html')

def vehicule_detail(request, pk):
    return render(request, 'vehicule_detail.html')

def vehicule_form(request, pk=None):
    if pk:
        form = views.VehiculeForm(request.POST, instance=views.Vehicule.objects.get(pk=pk))
    else:
        form = views.VehiculeForm(request.POST)
    return render(request, 'vehicule_form.html', {'form': form})

def marque_list(request):
    return render(request, 'marque_list.html')

def marque_form(request, pk=None):
    if pk:
        form = views.MarqueForm(request.POST, instance=views.Marque.objects.get(pk=pk))
    else:
        form = views.MarqueForm(request.POST)
    return render(request, 'marque_form.html', {'form': form})

def modele_list(request):
    return render(request, 'modele_list.html')

def modele_form(request, pk=None):
    if pk:
        form = views.ModeleForm(request.POST, instance=views.Modele.objects.get(pk=pk))
    else:
        form = views.ModeleForm(request.POST)
    return render(request, 'modele_form.html', {'form': form})

def document_list(request):
    return render(request, 'document_list.html')

def document_form(request, pk=None):
    if pk:
        form = views.DocumentForm(request.POST, instance=views.Document.objects.get(pk=pk))
    else:
        form = views.DocumentForm(request.POST)
    return render(request, 'document_form.html', {'form': form})

def intervention_list(request):
    return render(request, 'intervention_list.html')

def intervention_form(request, pk=None):
    if pk:
        form = views.InterventionForm(request.POST, instance=views.Intervention.objects.get(pk=pk))
    else:
        form = views.InterventionForm(request.POST)
    return render(request, 'intervention_form.html', {'form': form})

def depense_list(request):
    return render(request, 'depense_list.html')

def depense_form(request, pk=None):
    if pk:
        form = views.DepenseForm(request.POST, instance=views.Depense.objects.get(pk=pk))
    else:
        form = views.DepenseForm(request.POST)
    return render(request, 'depense_form.html', {'form': form})

def facture_list(request):
    return render(request, 'facture_list.html')

def facture_detail(request, pk):
    return render(request, 'facture_detail.html')

def importation_list(request):
    return render(request, 'importation_list.html')

def importation_form(request, pk=None):
    if pk:
        form = views.ImportationForm(request.POST, instance=views.Importation.objects.get(pk=pk))
    else:
        form = views.ImportationForm(request.POST)
    return render(request, 'importation_form.html', {'form': form})

def piece_list(request):
    return render(request, 'piece_list.html')

def piece_form(request, pk=None):
    if pk:
        form = views.PieceForm(request.POST, instance=views.Piece.objects.get(pk=pk))
    else:
        form = views.PieceForm(request.POST)
    return render(request, 'piece_form.html', {'form': form})

def location_list(request):
    return render(request, 'location_list.html')

def location_detail(request, pk):
    return render(request, 'location_detail.html')

def location_form(request, pk=None):
    if pk:
        form = views.LocationForm(request.POST, instance=views.Location.objects.get(pk=pk))
    else:
        form = views.LocationForm(request.POST)
    return render(request, 'location_form.html', {'form': form})

def contravention_list(request):
    return render(request, 'contravention_list.html')

def contravention_form(request, pk=None):
    if pk:
        form = views.ContraventionForm(request.POST, instance=views.Contravention.objects.get(pk=pk))
    else:
        form = views.ContraventionForm(request.POST)
    return render(request, 'contravention_form.html', {'form': form})

def user_list(request):
    return render(request, 'user_list.html')

def user_form(request, pk=None):
    if pk:
        form = views.UserForm(request.POST, instance=views.User.objects.get(pk=pk))
    else:
        form = views.UserForm(request.POST)
    return render(request, 'user_form.html', {'form': form})

def parc_vehicules(request):
    vehicules = Vehicule.objects.all()
    return render(request, 'parc_vehicules.html', {'vehicules': vehicules})

def reparations(request):
    return render(request, 'reparations.html')

def maintenance(request):
    return render(request, 'maintenance.html')

def carburant(request):
    return render(request, 'carburant.html')

def conducteurs(request):
    return render(request, 'conducteurs.html')

def documents(request):
    return render(request, 'documents.html')

def contraventions(request):
    return render(request, 'contraventions.html')

def imports(request):
    return render(request, 'imports.html')

def ventes(request):
    return render(request, 'ventes.html')

def locations(request):
    return render(request, 'locations.html')

def chiffre_affaires(request):
    return render(request, 'chiffre_affaires.html')

def parametrage(request):
    return render(request, 'parametrage.html')

def ajouter_vehicule(request):
    if request.method == 'POST':
        form = VehiculeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return render(request, 'vehicule_list.html')
    else:
        form = VehiculeForm()
    return render(request, 'vehicule_form.html', {'form': form})

def contravention_form(request):
    # À compléter avec le formulaire réel
    return render(request, 'contravention_form.html', {})

urlpatterns = [
    path('parc/', views.parc_vehicules, name='parc_vehicules'),
]
