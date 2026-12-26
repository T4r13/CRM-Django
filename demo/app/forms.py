from django import forms

from .models import *
from django.db.models import Count, Min, Max, Sum, Q, F
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User 
from django.core.validators import EmailValidator


class CreateUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']




# -------------------------------------------------------------------------------
class ProspectForm(forms.ModelForm):
    nom_par = forms.CharField(label='Nom', widget=forms.TextInput(attrs={'style': 'width: 100%;color:darkblue;padding:5px;font-size: 0.8em','disabled': False} ))
    class Meta:
        model = Partenaire        
        fields = '__all__'
        
        #exclude = ['author','created_date','updated_date','codefour_par','iscli_par','ispro_par','isfour_par']
#--------------------------------------------------------------------
class TypeActiviteForm(forms.ModelForm):
    class Meta:
        model = TypeActivite
        fields = '__all__'

        exclude = ['author','created_date','updated_date']
#--------------------------------------------------------------------
class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

        exclude = ['author','created_date','updated_date']

    def __init__(self, *args, **kwargs):
        super(ContactForm, self).__init__(*args, **kwargs)   

        self.fields['pre_cont'].required  = True
        self.fields['nom_cont'].required  = True
        #self.fields['soc_cont'].required  = True
        self.fields['email_cont'].required  = True
        self.fields['tel1_cont'].required  = False    


#--------------------------------------------------------------------
class OpportuniteForm(forms.ModelForm):
    desc_opr = forms.CharField(label='Description', widget=forms.TextInput(attrs={'style':'width: 100%; color:#666; padding:2px'}))
    obs_opr = forms.CharField(label='Observations', widget=forms.TextInput(attrs={'style':'width: 100%; color:red; padding:2px'}))

    class Meta:
        model = Opportunite
        fields = '__all__'

        exclude = ['created_date','updated_date','author','motif_opr','prediction', 'email_cont' ]

    def __init__(self, *args, **kwargs):
        super(OpportuniteForm, self).__init__(*args, **kwargs)   

        self.fields['nom_opr'].required  = True
        self.fields['desc_opr'].required  = True
        self.fields['obs_opr'].required  = False


        
        self.fields['soc_opr'].queryset = Partenaire.objects.filter(ispro_par=True).order_by('nom_par')
#--------------------------------------------------------------------
class ActiviteForm(forms.ModelForm):
    obj_act = forms.CharField(label='Objet', widget=forms.TextInput(attrs={'style':'width: 100%; color:#666; padding:2px', 'disabled': False} ))

    class Meta:
        model = Activite
        fields = '__all__'

        exclude = ['author','created_date','updated_date']  

    def __init__(self, *args, **kwargs):
        super(ActiviteForm, self).__init__(*args, **kwargs)   

        self.fields['opr_act'].disabled   = True
        # self.fields['datedeb_act'].widget.input_type = 'date'
        # self.fields['datefin_act'].widget.input_type = 'date'


#-------------------------------------------------------------------------------
class EmailForm(forms.Form):
    sujet = forms.CharField(label='Sujet', max_length=100)
    message = forms.CharField(label='Message', widget=forms.Textarea)
    fichier = forms.FileField(label='Fichier', required=False)  # Champ de fichier optionnel


#----------------------------------------------------------------------------
from django import forms
from .models import Profile

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile 
        fields = ['phone_number', 'profile_image']



class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            'username', 
            'first_name', 
            'last_name', 
            'email', 
        ]        