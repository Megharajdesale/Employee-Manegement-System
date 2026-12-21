from django.urls import path
from . import views
urlpatterns = [
    path('getempinfo/', views.GetEmpInfo, name='GetEmpInfo'),
    path('EmpInfo/', views.EmpInfo, name="EmpInfo"),
    path('GetShowAllEmp/', views.GetShowAllEmp, name='GetShowAllEmp'),
    path('SearchPage/', views.SearchPage, name='SearchPage'),
    path('GatUpdate/', views.GatUpdate, name='GatUpdate'),
    path('ShowforuserUpdate/', views.ShowforuserUpdate, name='ShowforuserUpdate'),
    path('UpdatePage/', views.UpdatePage, name='UpdatePage'),
    path('deletepage<int:emp_id>/', views.deletepage, name='deletepage'),
   
]
