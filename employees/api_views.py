from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Employee
from .serializers import EmployeeSerializer
from django.contrib.auth.models import User
from rest_framework import status


@api_view(['GET'])    #Means this function accepts only GET requests.
def employee_list_api(request):

    employees = Employee.objects.all()    
    serializer = EmployeeSerializer(employees, many=True)    #Converts all Employee objects into JSON
    # The many=True is important because we're serializing multiple employees
    return Response(serializer.data)


@api_view(['GET'])
def employee_detail_api(request, id):

    employee = get_object_or_404(Employee, id=id)

    serializer = EmployeeSerializer(employee)

    return Response(serializer.data)


@api_view(['POST'])
def employee_register_api(request):

    serializer = EmployeeSerializer(data=request.data)

    if serializer.is_valid():

        data = serializer.validated_data

        if User.objects.filter(username=data['username']).exists():

            return Response(
                {"error": "Username already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=data['username'],
            password=data['password'],
            email=data['email']
        )

        employee = Employee.objects.create(
            user=user,
            employee_id=data['employee_id'],
            name=data['name'],
            email=data['email'],
            department=data['department'],
            mobile_number=data['mobile_number'],
            date_of_joining=data['date_of_joining']
        )

        return Response(
            {
                "message": "Employee created successfully.",
                "employee_id": employee.id
            },
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT'])
def employee_update_api(request, id):

    employee = get_object_or_404(Employee, id=id)

    serializer = EmployeeSerializer(
        employee,
        data=request.data,
        partial=True
    )

    if serializer.is_valid():

        employee.employee_id = serializer.validated_data.get(
            'employee_id',
            employee.employee_id
        )

        employee.name = serializer.validated_data.get(
            'name',
            employee.name
        )

        employee.email = serializer.validated_data.get(
            'email',
            employee.email
        )

        employee.department = serializer.validated_data.get(
            'department',
            employee.department
        )

        employee.mobile_number = serializer.validated_data.get(
            'mobile_number',
            employee.mobile_number
        )

        employee.date_of_joining = serializer.validated_data.get(
            'date_of_joining',
            employee.date_of_joining
        )

        employee.save()

        return Response(
            {
                "message": "Employee updated successfully."
            },
            status=status.HTTP_200_OK
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['DELETE'])
def employee_delete_api(request, id):

    employee = get_object_or_404(Employee, id=id)

    # Delete linked Django User
    employee.user.delete()

    return Response(
        {
            "message": "Employee deleted successfully."
        },
        status=status.HTTP_200_OK
    )