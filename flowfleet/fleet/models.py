from django.db import models

class Vehicule(models.Model):
    nom = models.CharField(max_length=100)
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    annee = models.IntegerField()
    etat = models.CharField(max_length=50)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    numero_chassis = models.CharField(max_length=100)
    image = models.ImageField(upload_to='vehicules/', blank=True, null=True)
    # Ajoute d'autres champs selon tes besoins

    def __str__(self):
        return f"{self.nom} ({self.marque} {self.modele})"
