from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
from.models import RegisterForm
from django.views.decorators.csrf import csrf_exempt

def showdata(request):
    return HttpResponse("<h1> this is a django project </h1>")

@csrf_exempt
def Registerdata(request):
    if request.method =="POST":
        data=json.loads(request.body.decode("utf-8"))
        firstname=data.get("firstname")
        lastname=data.get("lastname")
        email=data.get("email")
        password=data.get("password")
        confirmpassword=data.get("confirmpassword")
        registernumber=data.get("registernumber")
        phone=data.get("phone")
        address=data.get("address")
        RegisterForm.objects.create(
            firstname=firstname,
            lastname=lastname,
            email=email,
            password=password,
            confirmpassword=confirmpassword,
            registernumber=registernumber,
            phone=phone,
            address=address
        )
        return JsonResponse({"message":"registered successfully"})   
    return JsonResponse({"error":"only post method is allow"})

@csrf_exempt
def login(request):
    if request.method=="POST":
        data=json.loads(request.body.decode("utf-8"))
        email=data.get("email")
        password=data.get("password")
        user=RegisterForm.objects.filter(email=email,password=password)
        if user:
            return JsonResponse({"Message":"Login Successfully"})
        else:
            return JsonResponse({"error":"Invalid email / password"})
    return JsonResponse({"error":"only post method is allow"})
@csrf_exempt
def file(request):
    if request.method=="POST":
        email=request.POST.get("email")
        queries=request.POST.get("queries")
        document=request.FILES.get("document")
        image=request.FILES.get("image")
        medialink=request.POST.get("medialink")
        file.objects.create(
            email=email,
            queries=queries,
            document=document,
            image=image,
            medialink=medialink
        )
        return JsonResponse({"message":"File Upload successfully"})   
    return JsonResponse({"error":"only post method is allow"})

@csrf_exempt
def getalldata(request):
    if request.method=="GET":
        users=RegisterForm.objects.all()
        data=[]
        for user in users:
            data.append({
                "firstname":user.firstname,
                "lastname":user.lastname,
                "password":user.password,
                "confirmpassword":user.comfirmpassword,
                "email":user.email,
                "registernumber":user.registernumber,
                "phone":user.phone,
                "address":user.address


        })
        print(users)
        return JsonResponse({"data":users})
    return JsonResponse({"error":"get method"})
       
@csrf_exempt
def updateuser(request):
    if request.method=="PUT":
        data=json.loads(request.body.decode("utf-8"))
        email=data.get("email")
        RegisterForm.objects.filter(email=email).update(
        firstname=data.get("firstname") ,
        lastname=data.get("lastname") ,
        email=data.get("email") ,
        password=data.get("password") ,
        confirmpassword=data.get("confirmpassword") ,
        registernumber=data.get("registernumber") ,
        phone=data.get("phone") ,
        address=data.get("address") 
        )
        return JsonResponse({"message":"update successfully"})   
    return JsonResponse({"error":"only PUT method"})

@csrf_exempt
def deleteuser(request):
    if request.method=="DELETE":
        data=json.loads(request.body.decode("utf-8"))
        email=data.get("email")
        users=RegisterForm.objects.filter(email=email)
        if users.exists():
            users.delete()
            return JsonResponse({"message":"remove successfully"}) 
        else:  
            return JsonResponse({"error":"not found"})
    return JsonResponse({"error":"only delete method"})



        


        
        
        



