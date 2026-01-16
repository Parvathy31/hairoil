from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('about/', views.about, name='about'),
    path('benefits/', views.benefits, name='benefits'),
    path('book-now/<int:product_id>/', views.book_now, name='book_now'),
    path('booking-preview/', views.booking_preview, name='booking_preview'),
    path("razorpay/", views.booking_razorpay_payment, name="razorpay"),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('product-management/', views.product_management,
         name='product_management'),
    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:product_id>/',
         views.edit_product, name='edit_product'),
    path('delete-product/<int:product_id>/',
         views.delete_product, name='delete_product'),
    path('my_bookings', views.my_bookings, name='my_bookings'),

    path('booking_product_view/<int:pk>',
         views.booking_product_view, name='booking_product_view'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
