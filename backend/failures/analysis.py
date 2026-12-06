from django.db.models import Count
from .models import Failure


def recurring(min_count=2):
    """Groups of failures sharing origin + root cause, seen at least min_count times."""
    rows = (Failure.objects.exclude(root_cause="")
            .values("origin__name", "root_cause")
            .annotate(n=Count("id")).filter(n__gte=min_count).order_by("-n"))
    return list(rows)


def by_field(field):
    return list(Failure.objects.values(field).annotate(n=Count("id")).order_by("-n"))


def monthly():
    from django.db.models.functions import TruncMonth
    return list(Failure.objects.annotate(m=TruncMonth("occurred_at")).values("m").annotate(n=Count("id")).order_by("m"))
