from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.decorators import action
from .models import Document
from .serializers import DocumentSerializer
from .permissions import DocumentRBAC
from .filters import DocumentFilter


class DocumentViewSet(viewsets.ModelViewSet):
    queryset = Document.objects.all().order_by("-created_at")
    serializer_class = DocumentSerializer
    permission_classes = [DocumentRBAC]
    parser_classes = [MultiPartParser, FormParser]
    filterset_class = DocumentFilter
    search_fields = ["filename", "mime_type"]
    ordering_fields = ["created_at", "filename", "size"]


    def perform_destroy(self, instance):
        return super().perform_destroy(instance)


    @action(detail=True, methods=["post"], url_path="deactivate")
    def deactivate(self, request, pk=None):
        obj = self.get_object()
        obj.is_active = False
        obj.save(update_fields=["is_active"])
        return Response({"status": "deactivated"})