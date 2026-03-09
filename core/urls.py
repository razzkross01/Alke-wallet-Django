from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('menu/', views.menu_view, name='menu'),
    path('logout/', views.logout_view, name='logout'),
    path('deposit/', views.deposit, name='deposit'),
    path('sendmoney/', views.sendmoney, name='sendmoney'),
    path('transactions/', views.transactions, name='transactions'),
    path('perfil/', views.perfil_view, name='perfil'),
    path('reportes/', views.ReportesView.as_view(), name='reportes'),

    #pruebas
    path('test403/', views.test403),
    path("test500/", views.test500)
]