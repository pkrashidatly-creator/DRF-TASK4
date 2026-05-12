from rest_framework.viewsets import ModelViewSet
from .models import Course
from .serializer import CourseSerializer

class CourseViewSet(ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer