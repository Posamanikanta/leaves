from django.urls import path
from .views import apply_leave

urlpatterns = [
    path('apply-leave/', apply_leave, name='apply_leave'),
]