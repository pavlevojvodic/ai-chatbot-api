from django.urls import path
from . import views
urlpatterns = [
    path('ask', views.ask_gpt),
    path('customer_info', views.save_customer_info),
    path('test_result', views.save_test_result),
]
