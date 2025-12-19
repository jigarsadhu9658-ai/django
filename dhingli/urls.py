from django.urls import path
from . import views


urlpatterns = [
    path('' , views.homepageview),
    path('home',views.homepageview),
    path('about',views.aboutpageview),
    path('contact',views.contactpageview),
    path('form',views.formpageview),
    path('process',views.formpageprocess),
]
