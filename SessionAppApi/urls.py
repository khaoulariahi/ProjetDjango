from .views import SessionViewSet
from rest_framework.routers import DefaultRouter
from django.urls import path, include


router=DefaultRouter()
router.register('sessions',SessionViewSet)
urlpatterns = [
    path('',include(router.urls))
]