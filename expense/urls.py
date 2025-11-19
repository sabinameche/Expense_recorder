from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('main/',views.main,name='main'),
    path('create_expense/',views.create_expense,name="create_expense"),
    path('update/<int:id>',views.update_data,name='update_data'),
    path('delete/<int:id>',views.delete,name="delete"),
]