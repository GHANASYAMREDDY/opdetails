from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages
from django.utils import timezone
from datetime import timedelta
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Patient, OPVisit
from .forms import PatientForm, OPVisitForm


# =========================
# LOGOUT
# =========================
@login_required
def logout_view(request):
    logout(request)
    return redirect("login")


# =========================
# HOME
# =========================
@login_required
def home(request):
    return redirect("home")


# =========================
# REGISTER OP
# =========================
@login_required
def register_op(request):
    if request.method == "POST":
        patient_form = PatientForm(request.POST)
        visit_form = OPVisitForm(request.POST)

        if patient_form.is_valid() and visit_form.is_valid():
            patient = patient_form.save()

            visit = visit_form.save(commit=False)
            visit.patient = patient
            visit.save()

            messages.success(request, "OP Registered Successfully")
            return redirect("today_ops")
    else:
        patient_form = PatientForm()
        visit_form = OPVisitForm()

    return render(request, "op/register.html", {
        "form": patient_form,
        "opvisit_form": visit_form
    })


# =========================
# TODAY OPS (SEARCH + PAGINATION)
# =========================
@login_required
def today_ops(request):
    today = timezone.localdate()
    search = request.GET.get("search", "")

    ops = OPVisit.objects.filter(
        visit_date=today
    ).select_related("patient")

    if search:
        ops = ops.filter(
            Q(patient__name__icontains=search) |
            Q(patient__phone__icontains=search)
        )

    ops = ops.order_by("-created_at")

    paginator = Paginator(ops, 25)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "op/today.html", {
        "page_obj": page_obj,
        "search": search
    })


# =========================
# TOMORROW OPS (SEARCH + PAGINATION)
# =========================
@login_required
def tomorrow_ops(request):
    tomorrow = timezone.localdate() + timedelta(days=1)
    search = request.GET.get("search", "")

    ops = OPVisit.objects.filter(
        visit_date=tomorrow
    ).select_related("patient")

    if search:
        ops = ops.filter(
            Q(patient__name__icontains=search) |
            Q(patient__phone__icontains=search)
        )

    ops = ops.order_by("-created_at")

    paginator = Paginator(ops, 25)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "op/tomorrow.html", {
        "page_obj": page_obj,
        "search": search,
        "tomorrow": tomorrow
    })


# =========================
# PRINT OP
# =========================
@login_required
def print_op(request, pk):
    op = get_object_or_404(OPVisit, id=pk)
    return render(request, "op/print_op.html", {
        "op": op
    })
