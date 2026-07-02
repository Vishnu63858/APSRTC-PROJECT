from django.shortcuts import render
from .models import Bus


def home(request):
    buses = []

    if request.method == 'POST':
        from_city = request.POST.get('from_city')
        to_city = request.POST.get('to_city')
        departure_date = request.POST.get('departure_date')

        buses = Bus.objects.filter(
            from_city__icontains=from_city,
            to_city__icontains=to_city,
            departure_date=departure_date
        )

    return render(request, 'index.html', {'buses': buses})


def ticket_status(request):
    return render(request, 'ticket_status.html')


def cancel_ticket(request):
    return render(request, 'cancel_ticket.html')


def track_service(request):
    return render(request, 'track_service.html')
def gallery(request):
    return render(request, 'gallery.html')


def wallet(request):
    return render(request, 'wallet.html')


def timetable(request):
    return render(request, 'timetable.html')


def grievances(request):
    return render(request, 'grievances.html')


def logistics(request):
    return render(request, 'logistics.html')


def contact(request):
    return render(request, 'contact.html')
def eticket_login(request):
    return render(request, 'eticket_login.html')


def atb_login(request):
    return render(request, 'atb_login.html')
