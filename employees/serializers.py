from rest_framework import serializers
from .models import Employee


class EmployeeSerializer(serializers.ModelSerializer):

    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:

        model = Employee

        fields = [
            'id',
            'username',
            'password',
            'employee_id',
            'name',
            'email',
            'department',
            'mobile_number',
            'date_of_joining'
        ]


# The Employee model doesn't have username and password, but our API needs them to create the linked Django User