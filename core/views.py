from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import TemplateView
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from .models import Cliente
from django.contrib import messages


#Contenido

def index(request):
    contexto = {
        "titulo": "Alke Web Base",
    }
    return render(request, 'core/index.html', contexto)



def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("menu")

        else:
            return render(request, "core/login.html", {
                "error": "Credenciales incorrectas"
            })

    return render(request, "core/login.html")


def logout_view(request):

    logout(request)

    return redirect("login")


@login_required
def menu_view(request):

    cliente = Cliente.objects.get(usuario=request.user)

    contexto = {
        "cliente": cliente
    }

    return render(request, "core/menu.html", contexto)

@login_required
def deposit(request):
    contexto = {
        "titulo": "Alke Web deposit",
    }
    return render(request, 'core/deposit.html', contexto)

@login_required
def sendmoney(request):
    contexto = {
        "titulo": "Alke Web sendmoney",
    }
    return render(request, 'core/sendmoney.html', contexto)

@login_required
def transactions(request):
    contexto = {
        "titulo": "Alke Web transactions",
    }
    return render(request, 'core/transactions.html', contexto)


@login_required
def perfil_view(request):

    cliente = Cliente.objects.get(usuario=request.user)

    if request.method == "POST":

        cliente.correo = request.POST.get("correo")
        cliente.telefono = request.POST.get("telefono")
        
        cliente.save()
        messages.success(request, "Perfil actualizado correctamente")
        
        return redirect("menu")

    contexto = {
        "cliente": cliente
    }

    return render(request, "core/perfil.html", contexto)


class ReportesView(LoginRequiredMixin, PermissionRequiredMixin, TemplateView):

    template_name = "core/reportes.html"
    permission_required = "core.view_reportes"
    
    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        clientes = Cliente.objects.select_related("usuario").all()

        context["clientes"] = clientes

        context["total_clientes"] = clientes.count()

        return context


#Control de Errores (pruebas)
def test403(request): #sin permmisos suficientes
    raise PermissionDenied

def test500(request): #error de sistema 500
    x = 1 / 0