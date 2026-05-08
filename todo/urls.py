from django.urls import include, path
from . import views

urlpatterns =[
    path('', views.index),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('update/<int:id>/',views.update,name='update')
]
