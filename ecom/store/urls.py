
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),
    path('product/<int:pk>', views.product, name='product'),
    path('category/<str:foo>', views.category, name='category'),
    path('category_summary/', views.category_summary, name='category_summary'),
    path('search/', views.search, name='search'),
    path('update_user/', views.update_user, name='update_user'),
    path('product_individual/<int:pk>', views.product_individual, name='product_individual'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
            path('process_order/', views.process_order, name='process_order'),
        path('remove_from_cart/<int:order_id>/', views.remove_from_cart, name='remove_from_cart'),
        path('update_cart_quantity/<int:order_id>/', views.update_cart_quantity, name='update_cart_quantity'),
        path('upload_product_image/<int:product_id>/', views.upload_product_image, name='upload_product_image'),
]
