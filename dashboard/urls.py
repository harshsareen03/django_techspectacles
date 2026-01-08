
from django.urls import path
from . import views
# from dashboard import views
urlpatterns = [
    
    
    path('', views.dashboard, name='dashboard'),

]

