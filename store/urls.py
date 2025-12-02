from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('privacy/', views.privacy, name='privacy'),
    path('TermsAndConditions/', views.TermsAndConditions, name='TermsAndConditions'),
    path('ContactUs/', views.ContactUs, name='ContactUs'),
    path('Shop/', views.Shop, name='Shop'),
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('list-product/', views.list_product, name='list_product'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path("cart/", views.Cart, name="Cart"),
    path("add-to-cart/<int:product_id>/<int:quantity>/", views.add_to_cart, name="add_to_cart"),
    path("update-cart/<int:product_id>/<str:action>/", views.update_cart, name="update_cart"),
    path("remove-item/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("place-order/", views.place_order, name="place_order"),
    path("contact/", views.contact_form, name="contact"),
    path("admin/orders/", views.admin_orders, name="admin_orders"),
    path("admin/orders/<int:order_id>/status/", views.change_order_status, name="change_order_status"),






]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)