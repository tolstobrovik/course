from rest_framework import status, mixins
from rest_framework.response import Response
from rest_framework.generics import GenericAPIView
from .models import Course
from .serializers import CourseSerializer

class CourseCrud(mixins.ListModelMixin,mixins.CreateModelMixin,mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,GenericAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    def get(self, request, pk=None):
        if pk is not None:
            return self.retrieve(request, pk=pk)
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    
    def put(self,request,pk):
        return self.update(request,pk = pk)
    
    def patch(self,request,pk):
        return self.partial_update(request, pk = pk)
    
    def delete(self, request, pk):
        return self.destroy(request,pk = pk)