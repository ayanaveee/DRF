from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list_view, name='category_list'),
    path('categories/create/', views.category_create_view, name='category_create'),
    path('categories/<int:category_id>/', views.category_detail_view, name='category_detail'),
    path('categories/<int:category_id>/update/', views.category_update_view, name='category_update'),
    path('tasks/', views.task_list_view, name='task_list'),
    path('tasks/create/', views.task_create_view, name='task_create'),
    path('tasks/<int:task_id>/', views.task_detail_view, name='task_detail'),
    path('tasks/<int:task_id>/update/', views.task_update_view, name='task_update'),
    path('user/register/', views.user_register_view),
    path('user/login/', views.user_login_view),
    path('user/logout/', views.user_logout_view)

]
