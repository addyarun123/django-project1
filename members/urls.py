from django.urls import path
from .import views

urlpatterns=[
    path('',views.home,name='home'),
    path('login/',views.login_view,name='login'),
    path('register/',views.register,name='register'),
    path('show',views.show_record,name='showrecord'),
    path('modify/<int:id>/',views.modifiy_record,name='modify'),
    path('delete/<int:id>/',views.delete_record,name='delete'),
    path('addpage/',views.add_record,name='addpage'),
    path('adminview/',views.admin_record,name='adminview'),
    path('logout/',views.logout_view,name='logout'),
]
