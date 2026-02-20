from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),

    # Véhicules
    path('vehicules/', views.vehicule_list, name='vehicule_list'),
    path('vehicules/<int:pk>/', views.vehicule_detail, name='vehicule_detail'),
    path('vehicules/add/', views.vehicule_form, name='vehicule_add'),
    path('vehicules/<int:pk>/edit/', views.vehicule_form, name='vehicule_edit'),

    # Marques & modèles
    path('marques/', views.marque_list, name='marque_list'),
    path('marques/add/', views.marque_form, name='marque_add'),
    path('marques/<int:pk>/edit/', views.marque_form, name='marque_edit'),
    path('modeles/', views.modele_list, name='modele_list'),
    path('modeles/add/', views.modele_form, name='modele_add'),
    path('modeles/<int:pk>/edit/', views.modele_form, name='modele_edit'),

    # Documents
    path('documents/', views.document_list, name='document_list'),
    path('documents/add/', views.document_form, name='document_add'),
    path('documents/<int:pk>/edit/', views.document_form, name='document_edit'),

    # Interventions
    path('interventions/', views.intervention_list, name='intervention_list'),
    path('interventions/add/', views.intervention_form, name='intervention_add'),
    path('interventions/<int:pk>/edit/', views.intervention_form, name='intervention_edit'),

    # Dépenses & factures
    path('depenses/', views.depense_list, name='depense_list'),
    path('depenses/add/', views.depense_form, name='depense_add'),
    path('depenses/<int:pk>/edit/', views.depense_form, name='depense_edit'),
    path('factures/', views.facture_list, name='facture_list'),
    path('factures/<int:pk>/', views.facture_detail, name='facture_detail'),

    # Importations
    path('importations/', views.importation_list, name='importation_list'),
    path('importations/add/', views.importation_form, name='importation_add'),
    path('importations/<int:pk>/edit/', views.importation_form, name='importation_edit'),

    # Pièces
    path('pieces/', views.piece_list, name='piece_list'),
    path('pieces/add/', views.piece_form, name='piece_add'),
    path('pieces/<int:pk>/edit/', views.piece_form, name='piece_edit'),

    # Locations
    path('locations/', views.location_list, name='location_list'),
    path('locations/add/', views.location_form, name='location_add'),
    path('locations/<int:pk>/', views.location_detail, name='location_detail'),
    path('locations/<int:pk>/edit/', views.location_form, name='location_edit'),

    # Contraventions
    path('contraventions/', views.contravention_list, name='contravention_list'),
    path('contraventions/add/', views.contravention_form, name='contravention_add'),
    path('contraventions/<int:pk>/edit/', views.contravention_form, name='contravention_edit'),
    path('contraventions/ajouter/', views.contravention_form, name='contravention_form'),

    # Utilisateurs
    path('users/', views.user_list, name='user_list'),
    path('users/add/', views.user_form, name='user_add'),
    path('users/<int:pk>/edit/', views.user_form, name='user_edit'),

    # Parc
    path('parc/', views.parc_vehicules, name='parc_vehicules'),

    # Réparations
    path('reparations/', views.reparations, name='reparations'),

    # Maintenance
    path('maintenance/', views.maintenance, name='maintenance'),

    # Carburant
    path('carburant/', views.carburant, name='carburant'),

    # Conducteurs
    path('conducteurs/', views.conducteurs, name='conducteurs'),

    # Documents
    path('documents/', views.documents, name='documents'),

    # Contraventions
    path('contraventions/', views.contraventions, name='contraventions'),

    # Imports
    path('imports/', views.imports, name='imports'),

    # Ventes
    path('ventes/', views.ventes, name='ventes'),

    # Locations
    path('locations/', views.locations, name='locations'),

    # Chiffre d'affaires
    path('chiffre_affaires/', views.chiffre_affaires, name='chiffre_affaires'),

    # Paramétrage
    path('parametrage/', views.parametrage, name='parametrage'),

    # Ajouter un véhicule
    path('ajouter_vehicule/', views.ajouter_vehicule, name='ajouter_vehicule'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)