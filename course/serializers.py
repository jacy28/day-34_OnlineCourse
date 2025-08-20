from rest_framework import serializers
from .models import Course, Module, Lesson, Instructor

class LessonSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Lesson
        fields = ['url', 'id', 'title', 'content', 'module']

class ModuleSerializer(serializers.HyperlinkedModelSerializer):
    lessons = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='lesson-detail')

    class Meta:
        model = Module
        fields = ['url', 'id', 'title', 'course', 'lessons']

class CourseSerializer(serializers.HyperlinkedModelSerializer):
    modules = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='module-detail')
    instructors = serializers.StringRelatedField(many=True)  

    class Meta:
        model = Course
        fields = ['url', 'id', 'title', 'description', 'instructors', 'modules']

class InstructorSerializer(serializers.HyperlinkedModelSerializer):
    courses = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='course-detail')

    class Meta:
        model = Instructor
        fields = ['url', 'id', 'name', 'email', 'courses']
