from rest_framework import serializers
from ..todos.models import Todo

class TodoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Todo
        fields = '__all__' #or ['id', 'title', 'description', 'completed', 'created']