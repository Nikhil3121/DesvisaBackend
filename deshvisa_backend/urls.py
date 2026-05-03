from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse   

def home(request):
    return HttpResponse("🚀 DesVisa Backend Running Successfully")

urlpatterns = [
    path('', home),   

    path('admin/', admin.site.urls),

    # API Endpoints
    path('api/auth/', include('accounts.urls')),
    path('api/services/', include('services.urls')),
    path('api/leads/', include('leads.urls')),
    path('api/payments/', include('payments.urls')),
]