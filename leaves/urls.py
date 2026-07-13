from django.urls import path
from . import views
from . import api_views

urlpatterns = [
    path('', views.apply_leave, name='apply_leave'),
    path('my-leaves/', views.my_leaves, name='my_leaves'),
    path('leave-list/', views.leave_list, name='leave_list'),
    path('approve/<int:id>/', views.approve_leave, name='approve_leave'),
    path('reject/<int:id>/', views.reject_leave, name='reject_leave'),

    path('api/', api_views.leave_list_api, name='leave_list_api'),
    path('api/<int:id>/', api_views.leave_detail_api, name='leave_detail_api'),
    path('api/apply/', api_views.apply_leave_api, name='apply_leave_api'),
    path('api/approve/<int:id>/', api_views.approve_leave_api, name='approve_leave_api'),
path('api/reject/<int:id>/', api_views.reject_leave_api, name='reject_leave_api'),
]