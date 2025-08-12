from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Category, Task
from .serializers import (
    CategoryListSerializer,
    CategoryCreateSerializer,
    TaskListSerializer,
    TaskCreateSerializer,
    TaskUpdateSerializer,
    TaskDetailSerializer,
    UserLoginSerializer,
    UserRegisterSerializer,
)
from django.contrib.auth import login, logout


@api_view(['GET'])
def category_list_view(request):
    categories = Category.objects.all()
    serializer = CategoryListSerializer(categories, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def category_create_view(request):
    serializer = CategoryCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'DELETE'])
def category_detail_view(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
    except Category.DoesNotExist:
        return Response({"error": "Нет такой категории"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CategoryListSerializer(category)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        category.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def category_update_view(request, category_id):
    try:
        category = Category.objects.get(id=category_id)
    except Category.DoesNotExist:
        return Response({"error": "Нет такой категории"}, status=status.HTTP_404_NOT_FOUND)

    serializer = CategoryCreateSerializer(category, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def task_list_view(request):
    tasks = Task.objects.all()
    serializer = TaskListSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def task_create_view(request):
    serializer = TaskCreateSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'DELETE'])
def task_detail_view(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Задание не найдено"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TaskDetailSerializer(task)
        return Response(serializer.data)

    elif request.method == 'DELETE':
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def task_update_view(request, task_id):
    try:
        task = Task.objects.get(id=task_id)
    except Task.DoesNotExist:
        return Response({"error": "Задание не найдено"}, status=status.HTTP_404_NOT_FOUND)

    serializer = TaskUpdateSerializer(task, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def user_register_view(request):
    serializer = UserRegisterSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status.HTTP_201_CREATED)

    return Response(status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def user_login_view(request):
    serializer = UserLoginSerializer(data=request.data, context={'request': request})

    if serializer.is_valid(raise_exception=True):
        user = serializer.validated_data['user']
        login(request, user)

        return Response(serializer.data, status.HTTP_200_OK)

    return Response(status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def user_logout_view(request):
    request.session.flush()
    return Response(status.HTTP_200_OK)