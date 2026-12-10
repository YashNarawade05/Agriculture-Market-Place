from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('equipment/add/', views.add_equipment, name='add_equipment'),
    path('equipment/<int:equipment_id>/<str:request_type>/', views.request_equipment, name='request_equipment'),
    path('my-requests/', views.my_requests, name='my_requests'),
    path('owner-requests/', views.owner_requests, name='owner_requests'),
    path('my-listings/', views.my_listings, name='my_listings'),
    path('request/<int:request_id>/<str:status>/', views.update_request, name='update_request'),
]
