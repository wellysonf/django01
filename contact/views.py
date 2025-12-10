from django.shortcuts import render
from .models import Contact

def inicial(request):
    contatos = Contact.objects.all()
    contexto = {
        'lista': contatos
    }
    return render(
        request,
        'contact/index.html',
        contexto
    )