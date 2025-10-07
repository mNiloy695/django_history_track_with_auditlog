from django.shortcuts import render
from .serializers import HistoryTrackSerializer
from rest_framework.generics import ListAPIView
from auditlog.models import LogEntry
# Create your views here.

class HistoryView(ListAPIView):
    queryset=LogEntry.objects.all()
    serializer_class=HistoryTrackSerializer


# class HistoryView(APIView):
#     def get(self, request):
#         logs = LogEntry.objects.all().order_by("-timestamp")
#         serializer = LogEntrySerializer(logs, many=True)
#         return Response(serializer.data)