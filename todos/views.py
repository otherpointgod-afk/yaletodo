from rest_framework import status, serializers
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Todo
from ..todoapis.serializers import TodoSerializer

# Create - post
# Retrieve - get
# Update - put/patch
# Delete - delete

class TodoView(APIView):
    # create
    def post(self, request):
        try:
            serializers = TodoSerializer(data=request.data)
            if serializers.is_valid():
                serializers.save()
                return Response(serializers.data, status=status.HTTP_201_CREATED)
            return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class TodoDetailView(APIView):
    # retrieve = get
    def get(self, request):
        try:
            todo = Todo.objects.all()
            serializer = TodoSerializer(todo, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class TodoDeleteView(APIView):
    # retrieve single todo - get
    def get(self, request, id):
        try:
            todo = Todo.objects.get(id=id)
            serializer = TodoSerializer(todo)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class TodoUpdateView(APIView): 
    # update
    def put(self, request,id):
        try:
            todo = Todo.objects.get(id=id)
            serializer = TodoSerializer(todo, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
    # delete
    def delete(self, request, id):
        try:
            todo = Todo.objects.get(id=id)
            todo.delete()
            return Response({'message': 'Todo deleted successfully.'}, status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

