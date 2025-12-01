from django.urls import path
from.import views
urlpatterns=[
    path("Register/",views.showdata),
    path("data/",views.Registerdata),
    path("login/",views.login),
    path("file/",views.file),
    path("get/",views.getalldata),
    path("update/",views.updateuser),
    path("del/",views.deleteuser)
]   