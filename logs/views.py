from django.db.models import Avg
from rest_framework.decorators import api_view
from rest_framework import status
from .models import RequestLog
from .serializers import RequestLogSerializer
from rest_framework.response import Response

@api_view(['POST'])
def create_request(request):
    serializer = RequestLogSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def list_requests(request):
    logs = RequestLog.objects.all()
    serializer = RequestLogSerializer(logs, many=True)
    return Response(serializer.data)

@api_view(["GET"])
def average_response_time(request):
    avg_value = RequestLog.objects.aggregate(avg=Avg("response_time"))["avg"]
    return Response({"average_response_time": avg_value})


    if not avg_value:
        avg_value = 0

    return Response({
        "average_response_time": round(avg_value, 2)
    })
