from django.shortcuts import render, redirect

from inventory.models import Items,Registeration



# Create your views here.
def add(request):
    if request.method=="POST":
        prt=Items()
        prt.name=request.POST["name"]
        prt.brand=request.POST["brand"]
        prt.price=request.POST["price"]
        prt.descriptions=request.POST["descriptions"]
        prt.image=request.FILES["image"]
        prt.stock=request.POST["stock"]
        prt.save()
        return redirect("home")
    return render(request,'add.html')

def home(request):
    prt=Items.objects.all()
    return render(request,'display.html',{"catalog":prt})

def details(request, id):

    prt = Items.objects.get(id=id)

    return render(request, 'viewanddelete.html', {'catalog': prt})


def delete(request, id):
    prt=Items.objects.get(id=id)
    prt.delete()
    return redirect("home")


def update(request, id):
    prt=Items.objects.get(id=id)
    if request.method=="POST":
        prt.name=request.POST["name"]
        prt.brand=request.POST["brand"]
        prt.price=request.POST["price"]
        prt.descriptions=request.POST["descriptions"]
        prt.stock=request.POST["stock"]
        if 'image' in request.FILES:
            prt.image=request.FILES["image"]
        prt.save()
        return redirect('details',id=prt.id)
    return render(request, 'update.html',{"catalog":prt})

def registerations(request):
    if request.method=="POST":
        rgt=Registeration()
        rgt.username=request.POST["username"]
        rgt.password=request.POST["password"]
        rgt.email=request.POST["email"]
        rgt.save()
        return redirect("login")
    return render(request,'registeration.html')
def login (request):
    if request.method =="POST":
        username=request.POST["username"]
        password=request.POST["password"]
        user=Registeration.objects.get(username=username,password=password)
        if user:
            request.session["userid"]=user.userid
            return redirect('home')
    return render(request,'logins.html')

