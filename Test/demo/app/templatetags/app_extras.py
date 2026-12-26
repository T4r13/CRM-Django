from django import template
from django.contrib.auth.models import Group
from django.contrib.auth.models import Permission


register = template.Library()

@register.filter(name='has_group')
def has_group(user, group_name):
    group = Group.objects.get(name=group_name)
    return group in user.groups.all()



@register.filter(name='has_access')
def has_access(user, perm_codename):
    return user.has_perm(perm_codename)