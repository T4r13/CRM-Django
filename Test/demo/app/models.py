from django.db import models
from app.models import *
#from stock.models import Article
from django.utils import timezone
from django.contrib.auth.models import User

from django.db.models.signals import post_save
from django.dispatch import receiver

# Create your models here.

CIVILITE = (
    ('Mr', 'Monsieur'),
    ('Mme', 'Madame'),
    ('Mlle', 'Mademoiselle'),
)

ETAT_ACTIVITE = (    
    ('A', 'En attente'),  
    ('P', 'Planifiée'),
    ('T', 'Terminée'),
)

URGENCE_OPPORTUNITE = (    
    ('H', 'Haute'),  
    ('M', 'Moyenne'),
    ('B', 'Basse'),
)

ORIGINE = (    
    ('1', 'Téléphone'),
    ('2', 'Email'),
    ('3', 'Séminaire'),
    ('4', 'Salon'),
    ('5', 'Web'),
    ('6', 'Bouche à Oreille'),
    ('7', 'Relation publique'),
)

FONCTION = (    
    ('DG', 'Directeur Général'),
    ('DC', 'Directeur Commercial'),
    ('DAF', 'DAF'),
    ('DA', 'Directeur Achats'),
    ('EC',  'Equipe Commercial'),
    ('DSI', 'DSI'),
    ('EC',  'Equipe Informatique'),
    ('DMG', 'Directeur Moyen Généraux'),
)

ETAT_OPPORTUNITE = (    
    ('NO', 'Nouveau'),
    ('QA', 'Qualifiée'), # Urgence, Budget, ...
    ('PR', 'Proposition'),
    ('GA', 'Gagné'),
    ('PE', 'Perdu'),    
)

MOTIF_PERTE = (    
    ('TC', 'Trop chère'),  
    ('MC', 'Manque de compétence'),
    ('PS', 'Pas assez de stock'), 
    ('AU', 'Autre'),        
)



#-------------------------------PROFILE---------------

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    profile_image = models.ImageField(upload_to='profile_images/', blank=True, null=True)

def __str__(self):
        return '%s %s' % (self.user.first_name, self.user.last_name)


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

#---------------------------------------------------------



class Partenaire(models.Model):
    nom_par = models.CharField(max_length=100)
    ispro_par = models.BooleanField(default=False) 
    tel1_par = models.CharField("Tél", max_length=20, blank=True, null=True)
    mf_par = models.CharField("MF", max_length=100, blank=True, null=True)
    rc_par = models.CharField("RC", max_length=100, blank=True, null=True)
    fax_par = models.CharField("FAX", max_length=20, blank=True, null=True)
    adresse_par = models.CharField("ADRESSE", max_length=255, blank=True, null=True)
    ville_par = models.CharField("VILLE", max_length=100, blank=True, null=True)

    # Add other fields as necessary
    
    def __str__(self):
        return self.nom_par
    

#-----------------------------------------------------------

    



#--------------------------------------------------------------------------------
class TypeActivite(models.Model):
    code_tact        = models.CharField("Code", max_length=10, blank=True, null=True)
    des_tact         = models.CharField("Designation", max_length=250, blank=True, null=True)
    logo_tact        = models.FileField("Logo", upload_to='app/static/images/logo', blank=True, null=True)  
    

    #--------------------
    author          = models.ForeignKey(User, on_delete=models.PROTECT)  
    created_date    = models.DateTimeField("Création",default=timezone.now)
    updated_date    = models.DateTimeField("Modification", blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'typeactivite'

    def __str__(self):
        return self.des_tact


#--------------------------------------------------------------------------------
class Contact(models.Model):
    pre_cont       = models.CharField("Prénom", max_length=100, blank=True, null=True)
    nom_cont       = models.CharField("Nom", max_length=100, blank=True, null=True)
    civ_cont       = models.CharField("Civilité", max_length=15, choices=CIVILITE, default='Mr', blank=True, null=True)
    fonc_cont      = models.CharField("Fonction", max_length=50, choices=FONCTION, default='EC', blank=True, null=True)    
    soc_cont       = models.ForeignKey(Partenaire, verbose_name='Société', blank=True, null=True, on_delete=models.PROTECT) 
    adr_cont       = models.CharField("Adresse", max_length=150, blank=True, null=True)
    email_cont     = models.EmailField("Email", max_length=150, blank=True, null=True)
    tel1_cont      = models.CharField("Tél. 1", max_length=20, blank=True, null=True)
    tel2_cont      = models.CharField("Tél. 2.", max_length=20, blank=True, null=True)
    ville_cont     = models.CharField("Ville", max_length=100, blank=True, null=True)
    pays_cont      = models.CharField("Pays", max_length=50, blank=True, null=True)
    cp_cont        = models.CharField("Code Postal", max_length=15, blank=True, null=True)
    linked_cont    = models.CharField("Linked In", max_length=250, blank=True, null=True)    
    #--------------------
    author          = models.ForeignKey(User, on_delete=models.PROTECT)  
    created_date    = models.DateTimeField("Création",default=timezone.now)
    updated_date    = models.DateTimeField("Modification", blank=True, null=True)

    class Meta:
        managed = True
        db_table = 'contact'

    def __str__(self):
        return self.pre_cont + ' ' + self.nom_cont 
#--------------------------------------------------------------------------------
class Opportunite(models.Model):
    #dom_opr        = models.CharField("Domaine", max_length=250, blank=True, null=True)
    nom_opr        = models.CharField("Sujet", max_length=250, blank=True, null=True)
    desc_opr       = models.CharField("Description", max_length=250, blank=True, null=True)
    org_opr        = models.CharField("Origine", max_length=30, choices=ORIGINE, blank=True, null=True)
    cont_opr       = models.ForeignKey(Contact, verbose_name='Contact', blank=True, null=True, on_delete=models.PROTECT)
    soc_opr  	   = models.ForeignKey(Partenaire, verbose_name='Prospect / Client', blank=True, null=True, on_delete=models.PROTECT) 
    urg_opr        = models.CharField("Urgence", max_length=30, choices=URGENCE_OPPORTUNITE, default='M', blank=True, null=True)
    dateech_opr    = models.DateField("Date Echéance", blank=True, null=True)
    budest_opr     = models.DecimalField("Budget estimé", max_digits=10, decimal_places=3, default=0)
    budmin_opr     = models.DecimalField("Budget min", max_digits=10, decimal_places=3, default=0)
    budmax_opr     = models.DecimalField("Budget max", max_digits=10, decimal_places=3, default=0)
    motif_opr      = models.CharField("Motif Perte", max_length=50, choices=MOTIF_PERTE, blank=True, null=True)
    obs_opr        = models.CharField("Observations", max_length=250, blank=True, null=True)
    etat_opr       = models.CharField("Etat", max_length=30, choices=ETAT_OPPORTUNITE, default="NO", blank=True, null=True)
    dateclo_opr    = models.DateField("Date Clôture", blank=True, null=True)
    #---------------------------
    
    email_cont      = models.EmailField("Email du contact", max_length=150, blank=True, null=True)

    #---------------------------
    author          = models.ForeignKey(User, on_delete=models.PROTECT)  
    created_date    = models.DateTimeField("Création",default=timezone.now)
    updated_date    = models.DateTimeField("Modification", blank=True, null=True)
    prediction = models.CharField(max_length=100, blank=True, null=True)  # Champ pour stocker la classe prédite





    
    class Meta:
        managed = True
        db_table = 'opportunite'
        permissions = (
            ("list_opportunite", "Lister les opportunités"), 
            ("view_opportunite_custom", "Détail opportunité"),
        )

    def __str__(self):
        return self.nom_opr
    

    def get_email_contact(self):
        if self.cont_opr:
            return self.cont_opr.email_cont
        return None

    def liste_activites(self):
        activites = Activite.objects.filter(opr_act=self.id).order_by('-datedeb_act') 
        return activites    

#--------------------------------------------------------------------------------
class Activite(models.Model):
    opr_act         = models.ForeignKey(Opportunite, verbose_name='Opportunite', on_delete=models.CASCADE) 
    tact_act        = models.ForeignKey(TypeActivite, verbose_name='Type Activité', on_delete=models.PROTECT) 
    obj_act         = models.CharField("Objet", max_length=250, blank=True, null=True)
    datedeb_act     = models.DateField("Date Début", blank=True, null=True)
    datefin_act     = models.DateField("Date Fin", blank=True, null=True)
    heuredeb_act    = models.TimeField("Heure Début", blank=True, null=True)
    heurefin_act    = models.TimeField("Heure Fin", blank=True, null=True)
    nbj_act         = models.IntegerField("Nb. Jours", blank=True, null=True)
    lieu_act        = models.CharField("Lieu", max_length=250, blank=True, null=True)
    etat_act        = models.CharField("Etat", max_length=30, choices=ETAT_ACTIVITE, default="A", blank=True, null=True)
    doc_act		    = models.FileField("Document", upload_to='app/static/documents/rapports', blank=True, null=True) 
    #--------------------
    author          = models.ForeignKey(User, on_delete=models.PROTECT)  
    created_date    = models.DateTimeField("Création", default=timezone.now)
    updated_date    = models.DateTimeField("Modification", blank=True, null=True)
    description = models.TextField(default="")

    class Meta:
        managed = True
        db_table = 'activite'
        permissions = (
            ("list_activite", "Lister les activités"),
            ("view_activite_custom", "Détail activité"),            
        )

   
    def __str__(self):
        return f"Activité {self.id}"








