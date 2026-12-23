from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'user', 'name', 'description', 'created_at']
        read_only_fields = ['id', 'user','created_at']

    def validate_name(self, value):
        user = self.context['request'].user

        if Category.objects.filter(
            user=user,
            name_iexact = value
        ).exists():
            raise serializers.ValidationError(
                "You already have a category based on this name"
            )
        return value
    
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id',
                  'user', 
                  'category',
                  'title',
                  'description',
                  'priority',
                  'deadline',
                  'status',
                  'created_at',
                  'updated_at']
        read_only_fields = ['id', 'user','created_at', 'updated_at']