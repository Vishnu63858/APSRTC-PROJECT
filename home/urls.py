from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('ticket-status/',
         views.ticket_status,
         name='ticket_status'),

    path('cancel-ticket/',
         views.cancel_ticket,
         name='cancel_ticket'),

    path('track-service/',
         views.track_service,
         name='track_service'),

    path('gallery/',
         views.gallery,
         name='gallery'),

    path('wallet/',
         views.wallet,
         name='wallet'),

    path('timetable/',
         views.timetable,
         name='timetable'),

    path('grievances/',
         views.grievances,
         name='grievances'),

    path('logistics/',
         views.logistics,
         name='logistics'),

    path('contact/',
         views.contact,
         name='contact'),
    path('eticket-login/',
     views.eticket_login,
     name='eticket_login'),

    path('atb-login/',
     views.atb_login,
     name='atb_login'),    
]