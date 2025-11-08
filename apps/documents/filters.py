import django_filters as df
from .models import Document


class DocumentFilter(df.FilterSet):
    created_at = df.DateFromToRangeFilter()
    filename = df.CharFilter(lookup_expr="icontains")
    owner = df.NumberFilter(field_name="owner__id")
    is_active = df.BooleanFilter()


    class Meta:
        model = Document
        fields = ["owner", "filename", "created_at", "is_active"]