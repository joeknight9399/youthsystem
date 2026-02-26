from django.urls import path
from . import views


urlpatterns = [
    # Member dashboard (personalized view after login)
    path("dashboard/", views.member_dashboard, name="member_dashboard"),

    # Member detail page
    path("<int:pk>/", views.member_detail, name="member_detail"),
    
    path('', views.member_list, name='member_list'),
    path('add/', views.member_create, name='member_create'),
    path('<int:pk>/edit/', views.member_update, name='member_update'),
    path('user/add/', views.user_create, name='user_create'),
    path('<int:pk>/delete/', views.member_delete, name='member_delete'),

    
    ]