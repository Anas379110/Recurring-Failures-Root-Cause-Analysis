from django.http import JsonResponse
from django.shortcuts import render
from .models import Failure, PreventiveAction
from . import analysis


def dashboard(request):
    ctx = {
        "total": Failure.objects.count(),
        "open": Failure.objects.filter(resolved=False).count(),
        "pending_actions": PreventiveAction.objects.filter(done=False).count(),
        "recurring": analysis.recurring(),
        "failures": Failure.objects.select_related("category", "origin")[:15],
    }
    return render(request, "failures/dashboard.html", ctx)


def api_stats(request):
    return JsonResponse({
        "by_category": analysis.by_field("category__name"),
        "by_origin": analysis.by_field("origin__name"),
        "by_severity": analysis.by_field("severity"),
        "monthly": [{"m": r["m"].strftime("%Y-%m"), "n": r["n"]} for r in analysis.monthly()],
        "recurring": analysis.recurring(),
    })


def health(request):
    return JsonResponse({"status": "ok", "failures": Failure.objects.count()})
