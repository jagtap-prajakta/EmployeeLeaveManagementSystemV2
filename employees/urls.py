from django.urls import path
from . import views
from . import api_views

urlpatterns = [

    path('', views.employee_list, name='employee_list'),
    path('add/', views.employee_add, name='employee_add'),
    path('update/<int:id>/', views.employee_update, name='employee_update'),
    path('delete/<int:id>/', views.employee_delete, name='employee_delete'),

    path('api/', api_views.employee_list_api, name='employee_list_api'),
    path('api/<int:id>/', api_views.employee_detail_api, name='employee_detail_api'),
    path('api/register/', api_views.employee_register_api, name='employee_register_api'),
    path('api/update/<int:id>/', api_views.employee_update_api, name='employee_update_api'),
    path('api/delete/<int:id>/', api_views.employee_delete_api, name='employee_delete_api')    

]