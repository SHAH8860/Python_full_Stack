from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import student
from .serializer import StudentSerializer
from rest_framework import status


@api_view(['GET'])
def student_list(request):
    students = student.objects.all()
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def student_create(request):
    serializer = StudentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# PUT - Update Student
@api_view(['PATCH'])
def student_update(request, pk):
    student_obj = get_object_or_404(student, pk=pk)

    serializer = StudentSerializer(
        student_obj,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# DELETE - Delete Student
@api_view(['DELETE'])
def student_delete(request, pk):
    student_obj = get_object_or_404(student, pk=pk)
    student_obj.delete()

    return Response(
        {"message": "Student deleted successfully"},
        status=status.HTTP_204_NO_CONTENT
    )