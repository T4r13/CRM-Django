from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.register_view,name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),


    # -----------------------------------------------------------------------------------
    path('', views.espace_crm, name='espace-crm'),
    path('dashboard/opportunite/<int:pk>/', views.dashboard_opportunite, name='dashboard_opportunite'),

    # -----------------------------------------------------------------------------------
    path('prospect/list/', views.ProspectList.as_view(), name='prospect_list'),
    path('prospect/view/<int:pk>/', views.ProspectDetail.as_view(), name='prospect_view'),
    path('prospect/new/', views.prospect_new, name='prospect_new'),
    path('prospect/edit/<int:pk>/', views.ProspectUpdate.as_view(), name='prospect_edit'),
    path('prospect/delete/<int:pk>/', views.ProspectDelete.as_view(), name='prospect_delete'),

    # -----------------------------------------------------------------------------------
    path('typeactivite/list/', views.TypeActiviteList.as_view(), name='typeactivite_list'),
    path('typeactivite/view/<int:pk>/', views.TypeActiviteDetail.as_view(), name='typeactivite_view'),
    path('typeactivite/new/', views.typeactivite_new, name='typeactivite_new'),
    path('typeactivite/edit/<int:pk>/', views.TypeActiviteUpdate.as_view(), name='typeactivite_edit'),
    path('typeactivite/delete/<int:pk>/', views.TypeActiviteDelete.as_view(), name='typeactivite_delete'),

    # -----------------------------------------------------------------------------------
    path('contact/list/', views.ContactList.as_view(), name='contact_list'),
    path('contact/view/<int:pk>/', views.ContactDetail.as_view(), name='contact_view'),
    path('contact/new/', views.contact_new, name='contact_new'),
    path('contact/edit/<int:pk>/', views.ContactUpdate.as_view(), name='contact_edit'),
    path('contact/delete/<int:pk>/', views.ContactDelete.as_view(), name='contact_delete'),

    # -----------------------------------------------------------------------------------
    path('opportunite/list/', views.OpportuniteList.as_view(), name='opportunite_list'),
    path('opportunite/view/<int:pk>/', views.OpportuniteDetail.as_view(), name='opportunite_view'),
    path('opportunite/new/', views.opportunite_new, name='opportunite_new'),
    path('opportunite/edit/<int:pk>/', views.OpportuniteUpdate.as_view(), name='opportunite_edit'),
    path('opportunite/delete/<int:pk>/', views.OpportuniteDelete.as_view(), name='opportunite_delete'),

    # -----------------------------------------------------------------------------------
    path('activite/new/<int:pk>/', views.activite_new, name='activite_new'),#problem de logique de date , date de debut tjr "ba3d" date de fin 
    path('activite/list/', views.ActiviteList.as_view(), name='activite_list'),
    path('activite/opportunite/list/<int:pk_opportunite>/', views.activite_opportunite_list, name='activite_opportunite_list'),
    path('activite/view/<int:pk>/', views.ActiviteDetail.as_view(), name='activite_view'),
    path('activite/edit/<int:pk>/', views.ActiviteUpdate.as_view(), name='activite_edit'),
    path('activite/delete/<int:pk>/', views.ActiviteDelete.as_view(), name='activite_delete'),

    #------------------------------------------------------------------------------------

    path('envoi_email/<int:pk>/', views.envoi_email, name='envoi_email'),
    path('email_confirmation/<int:pk>/', views.email_confirmation, name='email_confirmation'),

    #------------------------------------------------------------------------------------
    path('profile/<int:pk>/', views.user_profile_view, name='profile'),
    path('profiledash/<int:pk>/', views.profile_view, name='profiledashboard'),
    path('profile-update/<int:pk>', views.ProfileUpdateView.as_view(), name='profile-update'),






]




