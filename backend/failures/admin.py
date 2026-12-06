from django.contrib import admin
from .models import Category, Origin, Failure, PreventiveAction


class ActionInline(admin.TabularInline):
    model = PreventiveAction
    extra = 0


@admin.register(Failure)
class FailureAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "origin", "severity", "root_cause", "occurred_at", "resolved")
    list_filter = ("category", "origin", "severity", "resolved")
    search_fields = ("title", "root_cause")
    inlines = [ActionInline]


admin.site.register(Category)
admin.site.register(Origin)
admin.site.register(PreventiveAction)
