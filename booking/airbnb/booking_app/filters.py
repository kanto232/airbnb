import django_filters
from .models import Property, City



class PropertyFilter(django_filters.FilterSet):
    city = django_filters.ModelChoiceFilter(queryset=City.objects.all())
    stars = django_filters.NumberFilter(field_name='stars', lookup_expr='exact')

    class Meta:
        model = Property
        fields = ['price_per_night', 'city', 'stars']
