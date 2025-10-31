from django.urls import path

from .views import *

urlpatterns=[#path('',home_view),
             path('register/',register_view,name='register'),
             path('login/',login_view,name='login'),
             path('logout/',logout_view,name='logout'),
             path('add_address/',add_address,name='add_address'),
             path('show_add/',read_address,name='show_add'),
             path('update_add/<int:pk>/',update_add,name='update_add'),
             path('delete_add/<int:pk>/',delete_add,name='delete_add'),
             path('add_product/',add_product,name='add_product'),
             path('pro_detail/<int:pk>/',product_detail,name='pro_detail'),
             path('',show_product,name='show_prod'),
             path('show_prod/',show_product,name='show_prod'),
             path('add_to_cart/<int:pk>/',add_to_cart,name='add_to_cart'),
             path('show_cart/',cart_view,name='show_cart'),
             #path('remove/<int:pk>/',remove_cart_item,name='remove')
             path('place_order/',place_order,name='place_order'),
             path('order/<int:order_id>/', order_detail, name='order_detail'),
             path('confirm_order/<int:order_id>/',confirm_order,name='confirm_order'),
             path('show_order/',show_order,name='show_order'),
             path('profile/',profile_view,name='profile')
 ]