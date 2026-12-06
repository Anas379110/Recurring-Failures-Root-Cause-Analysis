from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Origin(models.Model):
    name = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.name


class Failure(models.Model):
    SEVERITY = [(1, "Low"), (2, "Medium"), (3, "High"), (4, "Critical")]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    origin = models.ForeignKey(Origin, on_delete=models.PROTECT)
    severity = models.IntegerField(choices=SEVERITY, default=2)
    root_cause = models.CharField(max_length=200, blank=True)
    occurred_at = models.DateTimeField()
    resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ["-occurred_at"]

    def __str__(self):
        return self.title


class PreventiveAction(models.Model):
    failure = models.ForeignKey(Failure, on_delete=models.CASCADE, related_name="actions")
    description = models.CharField(max_length=250)
    owner = models.CharField(max_length=100, blank=True)
    due = models.DateField(null=True, blank=True)
    done = models.BooleanField(default=False)

    def __str__(self):
        return self.description
