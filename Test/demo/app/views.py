from django.views.generic import ListView, DetailView 
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.shortcuts import redirect, render, get_object_or_404
from .forms import EmailForm
import os
from django.contrib import messages
from django.shortcuts import render
from django.template import loader

from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import User, Group
from django.views.generic import View

from datetime import date, datetime, timedelta
from django.conf import settings
from sklearn.tree import DecisionTreeClassifier

from .models import *
from .forms import *
from django.db.models.signals import post_save
from django.dispatch import receiver

#from app.util import *
from app.models import *

from django.core.mail import EmailMessage

from django.contrib.auth import authenticate, login , logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
# Create your views here.

#--------loginviews

def login_view(request):
    if request.user.is_authenticated:
        return redirect('espace-crm')

    else:
        if request.method == 'POST':
            username =request.POST.get('username')
            password =request.POST.get('password')
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request,user)
                return redirect('espace-crm')
            else :
                messages.info(request,'Username or Password is incorrect !!!')

        context={}
        return render(request, 'login.html',context)
    
    

def register_view(request):
    if request.user.is_authenticated:
        return redirect('espace-crm')
    
    else:
        form=CreateUserForm()

        if request.method == 'POST':
           form = CreateUserForm(request.POST)
           if form.is_valid():
                user = form.save()
                username=form.cleaned_data.get('username')
                group = Group.objects.get(name="Member")
                user.groups.add(group)
                messages.success(request,'account was created for ' +username)
                return redirect('login')

    context = {'form': form}

    return render(request,'crm/register.html',context)



def logout_view(request):
    logout(request)
    return redirect('login')



#--------PROFILE--------------
from django.contrib.auth.models import User
from django.http import HttpResponseRedirect
from django.views.generic import TemplateView


class ProfileUpdateView(LoginRequiredMixin, TemplateView):
    user_form = UserForm
    profile_form = ProfileUpdateForm
    template_name = 'crm/profile_update.html'

    def post(self, request,pk,*args, **kwargs):
        user=get_object_or_404(User,pk=pk)
        post_data = request.POST or None
        file_data = request.FILES or None

        user_form = UserForm(post_data, instance=request.user)
        profile_form = ProfileUpdateForm(post_data, file_data, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile is updated successfully!')
            return HttpResponseRedirect(reverse_lazy('profile', kwargs={'pk': pk}))
        else:
            messages.error(request, 'Error updating your profile.')

        return self.render_to_response(self.get_context_data(user_form=user_form, profile_form=profile_form))

    def get(self, request, pk, *args, **kwargs):
        user = get_object_or_404(User, pk=pk)
        user_form = UserForm(instance=user)
        profile_form = ProfileUpdateForm(instance=user.profile)
        return self.render_to_response(self.get_context_data(user_form=user_form, profile_form=profile_form))

@login_required(login_url='login')
def user_profile_view(request, pk):
    user = get_object_or_404(User, pk=pk)
    # Logique de vue pour afficher le profil de l'utilisateur
    return render(request, 'profile.html', {'user': user})


@login_required(login_url='login')
def profile_view(request, pk):
    user = get_object_or_404(User, pk=pk)
 

    # Logique de vue pour afficher le profil de l'utilisateur
    return render(request, 'profiledash.html', {'user': user})



# -----------------------------------------------------------------------------------
@login_required(login_url='login')
def espace_crm(request):
    context = {}
    template = loader.get_template('crm/espace_crm.html')
    return HttpResponse(template.render(context, request))  

# -----------------------------------------------------------------------------------
@login_required(login_url='login')
def dashboard_opportunite(request, pk):
    opportunite = get_object_or_404(Opportunite, pk=pk)

    return render(request, 'crm/dashboard_opportunite.html', {'opportunite': opportunite})

#--------------------------------------------------------------------------------------------------------------------------------
#------------------------------------------------         P R O S P E C T              ----------------------------------------------
#--------------------------------------------------------------------------------------------------------------------------------
class ProspectList(LoginRequiredMixin, ListView): 
    model = Partenaire
    queryset = Partenaire.objects.filter(ispro_par=True).order_by('nom_par')
    template_name = 'crm/prospect_list.html' 
    login_url = '/erp/'
    redirect_field_name = 'redirect_to'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Récupérer les groupes de l'utilisateur connecté
        user_groups = self.request.user.groups.values_list('name', flat=True)
        context['user_groups'] = user_groups
        return context
    
# -------------------------------------------------------------------------------------
class ProspectDetail(LoginRequiredMixin, DetailView): 
    model = Partenaire
    template_name = 'crm/prospect_detail.html' 

#@permission_required('stock.add_article',raise_exception=True)
# ----------------------------------------------------------------------------------
#@permission_required('crm.add_prospect')
@login_required(login_url='login')
def prospect_new(request):
    if request.method == "POST":
        form = ProspectForm(request.POST, request.FILES)
        if form.is_valid():
            prospect = form.save(commit=False)
            prospect.author = request.user 
            prospect.ispro_par = True
            prospect.save()
            messages.success(request, "Le prospect a été créé avec succès.")
            return redirect('prospect_list')  # Redirection vers l'URL nommée 'prospect_list'
    else:
        form = ProspectForm()
    return render(request, 'crm/prospect_form.html', {'form': form})  
# ----------------------------------------------------------------------------------

class ProspectUpdate(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Partenaire
    form_class = ProspectForm
    template_name = 'crm/prospect_form.html' 
    login_url = '/erp/'
    redirect_field_name = 'redirect_to'
    success_url = reverse_lazy('prospect_list')
    success_message = "Le prospect a été modifié avec succès!"
    permission_required = 'crm.update_prospect'
# -------------------------------------------------------------------------------------

class ProspectDelete(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Partenaire
    template_name = 'crm/prospect_confirm_delete.html'  # Spécifiez le modèle de template personnalisé
    login_url = '/erp/'
    redirect_field_name = 'redirect_to'
    success_url = reverse_lazy('prospect_list')
    success_message = "Le prospect a été supprimé avec succès!"

# -----------------------
# TYPE ACTIVITE
# -----------------------
# -----------------------------------------------------------------------------------
class TypeActiviteList(ListView): 
    model = TypeActivite
    queryset = TypeActivite.objects.all().order_by('-id')
    template_name = "crm/typeactivite_list.html"
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        # Récupérer les groupes de l'utilisateur connecté
        user_groups = self.request.user.groups.values_list('name', flat=True)
        context['user_groups'] = user_groups
        return context
    

    

# -------------------------------------------------------------------------------------
class TypeActiviteDetail(DetailView): 
    model = TypeActivite
    template_name = "crm/typeactivite_detail.html"

#@permission_required('stock.add_activite',raise_exception=True)
# ----------------------------------------------------------------------------------
@login_required(login_url='login')
def typeactivite_new(request):
    if request.method == "POST":
        form = TypeActiviteForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            activite = form.save(commit=False)            
            activite.author = request.user            
            activite.save()
            messages.success(request, "Le type d'activité a été créé avec succès.", 'alert-success')

            return redirect('typeactivite_list')  # Correction du nom de la vue
    else:
        form = TypeActiviteForm()
    return render(request, 'crm/typeactivite_form.html', {'form': form})
# ----------------------------------------------------------------------------------
class TypeActiviteUpdate(SuccessMessageMixin, UpdateView): 
    model = TypeActivite
    form_class = TypeActiviteForm
    success_url = reverse_lazy('typeactivite_list')
    success_message = "Le type activité a été modifié avec succès!"
    template_name = "crm/typeactivite_form.html"
# -------------------------------------------------------------------------------------
class TypeActiviteDelete(SuccessMessageMixin, DeleteView):
    model = TypeActivite
    success_url = reverse_lazy('typeactivite_list')
    success_message = "Le type activité a été supprimé avec succès!"    
    template_name="crm/typeactivite_confirm_delete.html"

# -----------------------
# CONTACT
# -----------------------
# -----------------------------------------------------------------------------------
class ContactList(ListView): 
    model = Contact
    template_name = 'crm/contact_list.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Récupérer les groupes de l'utilisateur connecté
        user_groups = self.request.user.groups.values_list('name', flat=True)
        context['user_groups'] = user_groups
        return context
    
# -------------------------------------------------------------------------------------
class ContactDetail(DetailView): 
    model = Contact
    template_name = "crm/contact_detail.html"

#@permission_required('stock.add_contact',raise_exception=True)
# ----------------------------------------------------------------------------------
@login_required(login_url='login')
def contact_new(request):    
    if request.method == "POST":
        form = ContactForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            contact = form.save(commit=False)            
            contact.author = request.user            
            contact.save()
            messages.success(request, "Le contact a été créé avec succès.", 'alert-success')
            return redirect('contact_list')  # Utiliser le nom de l'URL plutôt que l'URL elle-même
    else:
        form = ContactForm()
    return render(request, 'crm/contact_form.html', {'form': form})    
# ----------------------------------------------------------------------------------
class ContactUpdate(SuccessMessageMixin, UpdateView): 
    model = Contact
    form_class = ContactForm
    success_url = reverse_lazy('contact_list')
    success_message = "Le contact a été modifié avec succès!"
    template_name="crm/contact_form.html"
# -------------------------------------------------------------------------------------
class ContactDelete(SuccessMessageMixin, DeleteView):
    model = Contact
    success_url = reverse_lazy('contact_list')
    success_message = "Le contact a été supprimé avec succès!"    
    template_name="crm/contact_confirm_delete.html"

# -----------------------
# OPPORTUNITE
# -----------------------
# -----------------------------------------------------------------------------------

#----------------------
# application de l'algorithme d-tree
#-------------------------

class OpportuniteList(ListView, LoginRequiredMixin, PermissionRequiredMixin): 
    model = Opportunite
    permission_required = 'cms.list_opportunite'
    template_name = "crm/opportunite_list.html"
    queryset = Opportunite.objects.all().order_by('-created_date')

       
    def get_queryset(self):
        queryset = super(OpportuniteList, self).get_queryset()
        if  self.request.user.groups.filter(name='Manager').exists() == False:
            queryset = queryset.filter(author=self.request.user)
          
        return queryset
    

    def train_decision_tree_model(self, X_train, y_train):
        tree_model = DecisionTreeClassifier()
        tree_model.fit(X_train, y_train)
        return tree_model
    

    def predict_opportunite_class(self, opportunite, tree_model):
        #Vérifier si l'état de l'opportunité n'est ni "Gagné" ni "Perdu"
        if opportunite.etat_opr.strip() not in ['GA', 'PE']:

            if opportunite.dateech_opr and opportunite.urg_opr and opportunite.org_opr:
            # Créer les caractéristiques de l'opportunité
                features = [
                opportunite.dateech_opr.year,  # Année de l'échéance
                opportunite.dateech_opr.month,  # Mois de l'échéance
                opportunite.dateech_opr.day , # Jour de l'échéance
                opportunite.budest_opr,  # Budget estimé
                ['H', 'M', 'B'].index(opportunite.urg_opr),   # Urgence
                ['1','2','3','4','5','6','7'].index(opportunite.org_opr)

            ]

            # Prédire la classe de chaque opportunité
                classe_predite_tree = tree_model.predict([features])[0]
                return classe_predite_tree
            

        elif opportunite.etat_opr.strip() in ['GA']:
                return ' Opportunite gangne '
        elif opportunite.etat_opr.strip() in ['PE']:
                 return ' Opportunite perdu '
            
        else :
            return ' Données Invalides '
        

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_groups = self.request.user.groups.values_list('name', flat=True)
        context['user_groups'] = user_groups

        # Données d'entraînement
        X_train = [
            [2024, 6, 3, 600000,1,2],  # Exemple 1
            [2024, 8, 5, 150000,2,6],  # Exemple 2
            [2025, 1, 1, 149000,2,0],  # Exemple 3
            [2024, 7, 12, 80000,0,1],  # Exemple 4
            [2025, 12, 31, 80000,1,4],  # Exemple 5
            [2025, 1, 1, 1000,0 , 5]  # Exemple 6
        ]
        y_train = ['Opportunité forte', 'Opportunité forte', 'Opportunité moyenne', 
                    'Opportunité moyenne', 'Opportunité faible', 'Opportunité faible']

        # Entraînement du modèle
        tree_model = self.train_decision_tree_model(X_train, y_train)

        # Prédire les classes des opportunités
        opportunites = self.get_queryset()
        

        for opportunite in opportunites:
            prediction = self.predict_opportunite_class(opportunite, tree_model)
            opportunite.prediction = prediction
            opportunite.color_class = prediction.lower().replace(' ', '-')  # Convertir en classe CSS
            opportunite.save()

        context['opportunite_list'] = opportunites

    
        return context
 
    
    

    


# -------------------------------------------------------------------------------------
class OpportuniteDetail(LoginRequiredMixin, DetailView): 
    model = Opportunite
    template_name = "crm/opportunite_detail.html"
    #permission_required = 'cms.view_opportunite'

#@permission_required('stock.add_opportunite',raise_exception=True)
# ----------------------------------------------------------------------------------
def opportunite_new(request):    
    if request.method == "POST":
        form = OpportuniteForm(request.POST or None, request.FILES or None)
        if form.is_valid():
            opportunite = form.save(commit=False)            
            opportunite.author = request.user            
            opportunite.save()
            messages.success(request, "L'opportunité a été créée avec succès.")
            return redirect('opportunite_list')  # Utilisation du nom d'URL au lieu de l'URL directe
    else:
        form = OpportuniteForm()
    return render(request, 'crm/opportunite_form.html', {'form': form})   
# ----------------------------------------------------------------------------------
class OpportuniteUpdate(SuccessMessageMixin, UpdateView): 
    model = Opportunite
    form_class = OpportuniteForm
    success_url = reverse_lazy('opportunite_list')
    success_message = "L'opportunité a été modifiée avec succès!"
    permission_required = 'cms.change_opportunite'
    template_name = "crm/opportunite_form.html"

# -------------------------------------------------------------------------------------
class OpportuniteDelete(LoginRequiredMixin, PermissionRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Opportunite
    success_url = reverse_lazy('opportunite_list')
    success_message = "L'activité a été supprimée avec succès!"  
    permission_required = 'cms.delete_opportunite'
    template_name ="crm/opportunite_confirm_delete.html"
  
# -----------------------
# ACTIVITE
# -----------------------
#------------------------------------------------------------
#@permission_required('crm.add_activite')
@login_required(login_url='login')
def activite_new(request, pk):    
    opportunite = get_object_or_404(Opportunite, pk=pk)  
    activite = Activite.objects.filter(opr_act=pk)    
    if request.method == "POST": 
        form = ActiviteForm(request.POST or None, request.FILES or None, initial={'opr_act': opportunite.id})
        if form.is_valid():
            activite = form.save(commit=False)
            activite.author = request.user
            activite.opr_act = opportunite
            activite.save()
            return redirect('activite_opportunite_list' , pk_opportunite=pk)
    else:
        form = ActiviteForm(initial={'opr_act': opportunite.id})
    
    return render(request, 'crm/activite_form.html', {'form': form, 'opportunite':opportunite,'activite':activite, 'pk':pk})
#-------------------------------------------------------------------
class ActiviteList(ListView): 
    model = Activite 
    permission_required = 'cms.list_activite'
    template_name="crm/activite_list.html"

    def get_queryset(self):
        queryset = super(ActiviteList, self).get_queryset()
        if  self.request.user.groups.filter(name='Manager').exists() == False:
            queryset = queryset.filter(author=self.request.user)          
        return queryset
    
    def get_context_data(self, **kwargs):
        
        context = super().get_context_data(**kwargs)
        # Récupérer les groupes de l'utilisateur connecté
        user_groups = self.request.user.groups.values_list('name', flat=True)
        context['user_groups'] = user_groups
        return context
    
#------------------------------------------------------------
@login_required(login_url='login')
def activite_opportunite_list(request, pk_opportunite):
    opportunite = get_object_or_404(Opportunite, pk=pk_opportunite)
    activites = Activite.objects.filter(opr_act=pk_opportunite)
    user_groups = request.user.groups.values_list('name', flat=True)


    
    return render(request, 'crm/activite_opportunite_list.html', {'opportunite':opportunite,'activites':activites ,'user_groups': user_groups})
#---------------------------------------------------------
class ActiviteDetail(DetailView): 
    model = Activite
    template_name = "crm/activite_detail.html"
    permission_required = 'cms.view_activite'

#--------------------------------------------------------- 
class ActiviteUpdate(SuccessMessageMixin, UpdateView): 
    model = Activite
    form_class = ActiviteForm
    success_url = reverse_lazy('activite_list')
    success_message = "L'activité a été modifiée avec succès!"
    permission_required = 'cms.change_activite'
    template_name = "crm/activite_form.html"
#------------------------------------------------------------  
class ActiviteDelete(SuccessMessageMixin, DeleteView):
    model = Activite
    success_url = reverse_lazy('activite_list')
    success_message = "L'activité a été supprimée avec succès!"   
    permission_required = 'cms.delete_activite'
    template_name="crm/activite_confirm_delete.html"




#--------------------------------------------


def handle_uploaded_file(f, filename):
    # Construire le chemin complet du fichier dans le répertoire spécifié
    filepath = os.path.join(settings.MEDIA_ROOT, filename)
    with open(filepath, 'wb+') as destination:
        for chunk in f.chunks():
            destination.write(chunk)


#----------------------------------------------------------------
@login_required(login_url='login')
def envoi_email(request, pk):
    opportunite = get_object_or_404(Opportunite, pk=pk)
    
    if request.method == 'POST':
        form = EmailForm(request.POST, request.FILES)
        if form.is_valid():
            destinataire = opportunite.cont_opr.email_cont  # Récupérer l'e-mail du contact de l'opportunité
            sujet = form.cleaned_data['sujet']
            message = form.cleaned_data['message']
            fichier = request.FILES.get('fichier')
            request.session['destinataire'] = destinataire
            request.session['sujet'] = sujet
            request.session['message'] = message
            if fichier:
                handle_uploaded_file(fichier, fichier.name)  # Enregistrer le fichier téléchargé
                request.session['fichier'] = fichier.name  # Enregistrer le nom du fichier dans la session
            return redirect('email_confirmation', pk=pk)
    else:
        form = EmailForm()
    return render(request, 'crm/envoi_email.html', {'form': form, 'opportunite': opportunite})
from django.core.exceptions import ValidationError

@login_required(login_url='login')
def email_confirmation(request, pk):
    if request.method == 'POST':
        destinataire = request.session.get('destinataire')
        sujet = request.session.get('sujet')
        message = request.session.get('message')
        fichier_name = request.session.get('fichier')  # Récupérer le nom du fichier depuis la session

        email = EmailMessage(
            sujet,
            message,
            'bchirtarak@gmail.com',
            [destinataire],
        )
 
        # Attacher le fichier en utilisant le nom récupéré de la session
        if fichier_name:
            fichier_path = os.path.join(settings.MEDIA_ROOT, fichier_name)  # Chemin complet du fichier
            file_size = os.path.getsize(fichier_path)  # Taille du fichier en bytes

            max_file_size = 1024 * 1024 * 100  # 100MB
            min_file_size = 1024 * 1024 * 0.01  # 10KB

            if file_size > max_file_size:
                raise ValidationError(u"Le fichier doit être au plus 100MB.")
            
            if file_size < min_file_size:
                raise ValidationError(u"Le fichier doit être au moins 10KB.")



            email.attach_file(fichier_path)

           

        #---------------
        #condition sur la taille de fichier attachee ....
        #---------------   

        email.send()

        opportunite = get_object_or_404(Opportunite, pk=pk)
        type_activite_envoi_email = TypeActivite.objects.get(des_tact="Envoi d'email")

        Activite.objects.create(
            tact_act=type_activite_envoi_email,
            description=f"Email envoyé à {destinataire} - Sujet: {sujet}",
            opr_act=opportunite,
            obj_act=sujet,
            author=request.user,
            datedeb_act=timezone.now()
        )

        # Supprimer les clés de la session s'ils existent
        if 'destinataire' in request.session:
            del request.session['destinataire']
        if 'sujet' in request.session:
            del request.session['sujet']
        if 'message' in request.session:
            del request.session['message']
        if 'fichier' in request.session:
            del request.session['fichier']

        return redirect('activite_opportunite_list', pk_opportunite=pk)
    else:
        return render(request, 'crm/email_confirmation.html')

