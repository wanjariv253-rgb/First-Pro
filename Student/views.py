from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializers import StudentSerializer
from django.db.models import Q
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny


@api_view(['GET', 'POST', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def student_list_create(request, roll_no=None):
    
# ------------------ GET ------------------
    if request.method == 'GET':
        if roll_no:  # If roll_no is provided, fetch specific student
            students = Student.objects.filter(roll_no=roll_no)
            if not students.exists():
                return Response(
                    {
                        "success": False,
                        "message": "Student not found.",
                        "data": [],
                    },
                    status=status.HTTP_404_NOT_FOUND,
                )
            serializer = StudentSerializer(students, many=True)
            return Response(
                {
                    "success": True,
                    "message": "Student record fetched successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )

        else:  # If no roll_no, fetch all students
            students = Student.objects.all()
            serializer = StudentSerializer(students, many=True)
            return Response(
                {
                    "success": True,
                    "message": "All student records fetched successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )


# ------------------ POST ------------------
    elif request.method == 'POST':
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(
                {
                    "success": True,
                    "message": "Student created successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {
                "success": False,
                "message": "Failed to create student.",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )


# ------------------ PUT ------------------
    elif request.method == 'PUT':
        if not roll_no:
            return Response(
                {
                    "success": False,
                    "message": "roll_no is required in URL for update.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            student = Student.objects.get(roll_no=roll_no)
        except Student.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Student not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = StudentSerializer(student, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save(updated_by=request.user)
            return Response(
                {
                    "success": True,
                    "message": "Student updated successfully.",
                    "data": serializer.data,
                },
                status=status.HTTP_200_OK,
            )

        return Response(
            {
                "success": False,
                "message": "Failed to update student.",
                "errors": serializer.errors,
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

# ------------------ DELETE ------------------
    elif request.method == 'DELETE':
        if not roll_no:
            return Response(
                {
                    "success": False,
                    "message": "roll_no is required in the URL to delete a student record.",
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            student = Student.objects.get(roll_no=roll_no)
            student.delete()
            return Response(
                {
                    "success": True,
                    "message": "Student deleted successfully.",
                },
                status=status.HTTP_200_OK,
            )

        except Student.DoesNotExist:
            return Response(
                {
                    "success": False,
                    "message": "Student not found.",
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        
# Get total number of students
@api_view(['GET'])
@permission_classes([AllowAny])
def total_students(request):
    count = Student.objects.count()
    return Response({'total_students': count})

# Search student by name (using path param)
@api_view(['GET'])
@permission_classes([AllowAny])
def get_student_by_name(request, name):
    students = Student.objects.filter(name__icontains=name)
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

# Search student by roll number (using path param)
# @api_view(['GET'])
# def get_student_by_rollno(request, roll_no):
#     students = Student.objects.filter(roll_no=roll_no)
#     serializer = StudentSerializer(students, many=True)
#     return Response(serializer.data)

# Search student by city (using path param)
@api_view(['GET'])
@permission_classes([AllowAny])  # Must be immediately above function
def get_student_by_city(request, city):
    students = Student.objects.filter(city__icontains=city)
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data)

# Get total number of students in BCA course
@api_view(['GET'])
@permission_classes([AllowAny])
def total_bca_students(request):
    # Debug print to confirm stored values
    all_courses = list(Student.objects.values_list('course', flat=True))
    print("Courses in DB:", all_courses)

    count = Student.objects.filter(course='BCA').count()
    return Response({'total_bca_students': count})


# Update student by roll number
# @api_view(['PUT'])
# @permission_classes([IsAuthenticated])
# def update_student(request, roll_no):
#     try:
#         student = Student.objects.get(roll_no=roll_no)
#     except Student.DoesNotExist:
#         return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)

#     serializer = StudentSerializer(student, data=request.data, partial=True)
#     if serializer.is_valid():
#         serializer.save(updated_by=request.user)
#         return Response(serializer.data)
#     return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # Delete student by roll number
# @api_view(['DELETE'])
# def delete_student(request, roll_no):
#     try:
#         student = Student.objects.get(roll_no=roll_no)
#         student.delete()
#         return Response({'message': 'Student deleted successfully'})
#     except Student.DoesNotExist:
#         return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)