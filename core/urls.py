from rest_framework.routers import DefaultRouter
from .views import MovieModelViewSet
from . import views

router = DefaultRouter()
router.register("movie", MovieModelViewSet)



urlpatterns = router.urls