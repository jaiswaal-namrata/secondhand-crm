"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path
from django.views.generic import RedirectView

from .views import frontend_file, home

urlpatterns = [
    path('', home, name='home'),
    path('accounts/', include('apps.accounts.urls')),
    path('shop/', include('apps.catalog.urls')),
    path('bag/', include('apps.cart.urls')),
    path('customer/', include('apps.customers.urls')),
    path('index.html', frontend_file, {'filename': 'index.html'}),
    path('products.html', frontend_file, {'filename': 'products.html'}),
    path('cart.html', frontend_file, {'filename': 'cart.html'}),
    path('checkout.html', frontend_file, {'filename': 'checkout.html'}),
    path(
        'product-details.html',
        frontend_file,
        {'filename': 'product-details.html'},
    ),
    path(
        'login.html',
        RedirectView.as_view(pattern_name='accounts:login'),
    ),
    path(
        'register.html',
        RedirectView.as_view(pattern_name='accounts:register'),
    ),
    path(
        'admin/login.html',
        RedirectView.as_view(pattern_name='accounts:staff_login'),
    ),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
