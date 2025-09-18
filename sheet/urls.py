from django.urls import path
from . import views

urlpatterns = [
    
    path('create/', views.create_text_file),
    path('read/<int:name_id>/', views.read_txt_file),
    path('update/<int:name_id>/', views.update_txt_file), 
    path('delete/<int:name_id>/', views.delete_file),   
    path('list/', views.show_list_file),
]