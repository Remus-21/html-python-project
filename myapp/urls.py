from django.urls import path 
from . import views

app_name = 'myapp'

urlpatterns = [
    # Main pages
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Book management
    path('books/', views.booksinventory, name='booksinventory'),
    
    # Member management
    path('members/', views.members, name='members'),
    
    # Issue and return management
    path('issue-return/', views.issue_return, name='issue_return'),
]