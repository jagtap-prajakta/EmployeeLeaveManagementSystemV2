from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Leave
from .serializers import LeaveSerializer
from django.shortcuts import get_object_or_404
from rest_framework import status




@api_view(['GET'])
def leave_list_api(request):

    leaves = Leave.objects.all().order_by('-applied_on')
    serializer = LeaveSerializer(leaves, many=True)

    return Response(serializer.data)


# get leave by ID
@api_view(['GET'])
def leave_detail_api(request, id):

    leave = get_object_or_404(Leave, id=id)
    serializer = LeaveSerializer(leave)

    return Response(serializer.data)



# Apply leave API
@api_view(['POST'])
def apply_leave_api(request):

    serializer = LeaveSerializer(data=request.data)

    if serializer.is_valid():

        serializer.save(status='Pending')

        return Response(
            {
                "message": "Leave applied successfully."
            },
            status=status.HTTP_201_CREATED
        )

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# approve leave
@api_view(['PUT'])
def approve_leave_api(request, id):

    leave = get_object_or_404(Leave, id=id)
    leave.status = 'Approved'
    leave.save()

    return Response(
        {
            "message": "Leave approved successfully."
        },
        status=status.HTTP_200_OK
    )



# reject api
@api_view(['PUT'])
def reject_leave_api(request, id):

    leave = get_object_or_404(Leave, id=id)
    leave.status = 'Rejected'
    leave.save()

    return Response(
        {
            "message": "Leave rejected successfully."
        },
        status=status.HTTP_200_OK
    )