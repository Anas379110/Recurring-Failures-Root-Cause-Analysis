import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from failures.models import Category, Origin, Failure, PreventiveAction


class Command(BaseCommand):
    help = "Load sample records so the dashboard has data."

    def handle(self, *a, **o):
        if Failure.objects.exists():
            return
        random.seed(7)
        cats = [Category.objects.create(name=n) for n in ["Mechanical", "Electrical", "Software", "Service delivery"]]
        orgs = [Origin.objects.create(name=n) for n in ["Packaging line", "Cooling unit", "Billing system", "Call centre"]]
        causes = ["Worn bearing", "Voltage drop", "Unpatched release", "Missing handover note", ""]
        now = timezone.now()
        for i in range(40):
            f = Failure.objects.create(
                title=f"Incident #{i+1}", category=random.choice(cats), origin=random.choice(orgs),
                severity=random.randint(1, 4), root_cause=random.choice(causes),
                occurred_at=now - timedelta(days=random.randint(0, 180)), resolved=random.random() > .35)
            if i % 4 == 0:
                PreventiveAction.objects.create(failure=f, description="Review maintenance schedule", owner="Ops", done=i % 8 == 0)
        self.stdout.write("seeded")
