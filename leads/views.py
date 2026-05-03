"""
leads/views.py
Views for Lead creation and admin management
"""

from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Lead
from .serializers import LeadSerializer, LeadListSerializer


class LeadViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Lead management
    POST /api/leads/ - Create new lead (public)
    GET /api/leads/ - List all leads (admin only)
    GET /api/leads/{id}/ - Get single lead (admin only)
    PUT /api/leads/{id}/ - Update lead (admin only)
    DELETE /api/leads/{id}/ - Delete lead (admin only)
    """

    queryset = Lead.objects.all()
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name', 'email', 'company', 'project_type']
    ordering_fields = ['created_at', 'status']
    ordering = ['-created_at']

    def get_permissions(self):
        """
        Allows public users to create leads
        Only admin users can list, retrieve, update, delete
        """
        if self.action == 'create':
            permission_classes = [permissions.AllowAny]
        else:
            permission_classes = [permissions.IsAdminUser]

        return [permission() for permission in permission_classes]

    def get_serializer_class(self):
        """Use different serializer for list view"""
        if self.action == 'list':
            return LeadListSerializer
        return LeadSerializer

    @action(detail=False, methods=['get'])
    def by_status(self, request):
        """
        GET /api/leads/by_status/?status=new
        Get leads filtered by status (admin only)
        """
        if not request.user.is_admin:
            return Response(
                {'error': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )

        status_filter = request.query_params.get('status')
        if not status_filter:
            return Response(
                {'error': 'status parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        leads = Lead.objects.filter(status=status_filter)
        serializer = self.get_serializer(leads, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def update_status(self, request, pk=None):
        """
        POST /api/leads/{id}/update_status/
        Update lead status (admin only)
        """
        if not request.user.is_admin:
            return Response(
                {'error': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )

        lead = self.get_object()
        new_status = request.data.get('status')

        if not new_status:
            return Response(
                {'error': 'status parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        valid_statuses = [choice[0] for choice in Lead.STATUS_CHOICES]
        if new_status not in valid_statuses:
            return Response(
                {'error': f'Invalid status. Choose from: {valid_statuses}'},
                status=status.HTTP_400_BAD_REQUEST
            )

        lead.status = new_status
        lead.save()

        serializer = LeadSerializer(lead)
        return Response(
            {
                'message': 'Lead status updated',
                'lead': serializer.data
            },
            status=status.HTTP_200_OK
        )

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        GET /api/leads/stats/
        Get lead statistics (admin only)
        """
        if not request.user.is_admin:
            return Response(
                {'error': 'Admin access required'},
                status=status.HTTP_403_FORBIDDEN
            )

        total_leads = Lead.objects.count()
        new_leads = Lead.objects.filter(status='new').count()
        converted_leads = Lead.objects.filter(status='converted').count()

        stats_by_type = {}
        for project_type, _ in Lead.PROJECT_TYPE_CHOICES:
            stats_by_type[project_type] = Lead.objects.filter(
                project_type=project_type
            ).count()

        return Response({
            'total_leads': total_leads,
            'new_leads': new_leads,
            'converted_leads': converted_leads,
            'by_project_type': stats_by_type
        })