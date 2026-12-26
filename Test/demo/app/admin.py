from django.contrib import admin

# Register your models here.

from .models import Opportunite, Contact, TypeActivite, Activite ,Partenaire,Profile

# Register your models here.

from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User


admin.site.register(Profile)
admin.site.register(Opportunite)
admin.site.register(Contact)
admin.site.register(TypeActivite)
admin.site.register(Activite)
admin.site.register(Partenaire)

