from django.shortcuts import render, redirect

from .models import Cliente #Criar view de cadastro

# Create your views here.

from .models import Cliente

def buscar_cliente(request):

    cliente =None

    id_cliente = request.GET.get("id_cliente")

    if id_cliente:

        cliente = Cliente.objects.filter(id=id_cliente).first()
    
    return render(request, "appNetFlix/buscar.html", {"cliente": cliente})

def home(request):
    return render(request, "appNetFlix/home.html")


#Criar view de cadastro

def cadastrar_cliente(request):

    if request.method == "POST":

        nome = request.POST.get("nome")

        email = request.POST.get("email")

        plano = request.POST.get("plano")

        Cliente.objects.create(
            nome=nome,
            email=email,
            plano=plano
        )

        return redirect('/')

    return render(request, "appNetFlix/cadastro.html")

