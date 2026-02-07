from django.contrib import admin
from .models import Patient, OPVisit

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('op_number', 'name', 'age', 'phone', 'created_at')
    search_fields = ('name', 'phone')


@admin.register(OPVisit)
class OPVisitAdmin(admin.ModelAdmin):
    list_display = ('patient', 'visit_date', 'valid_until')
    list_filter = ('visit_date',)
    date_hierarchy = 'visit_date'
