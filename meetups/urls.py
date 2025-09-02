from django.urls import path, include;
from . import views

urlpatterns = [
    path('meetups', views.index, name='all-meetups'), # our-domain.com/meetups
    path('meetups/<slug:meetup_slug>/success', views.confirm_registration, name='confirm-registration'), # our-domain.com/meetups/success
    path('meetups/<slug:meetup_slug>', views.meetup_details, name='meetup-detail'), # our-domain.com/meetups/<dynamic-path-segment>
]