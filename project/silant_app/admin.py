
from django.contrib import admin
from .models import Machine, ServiceEvent, Claim, Ref, Profile
@admin.register(Machine)
class MachineAdmin(admin.ModelAdmin):
    list_display = ('serial_number','model','engine_model','ship_date','client','service_company')
    search_fields = ('serial_number','model','engine_model','transmission_model','steer_axle_model','drive_axle_model')
    list_filter = ('model','engine_model','transmission_model','steer_axle_model','drive_axle_model')
@admin.register(ServiceEvent)
class ServiceEventAdmin(admin.ModelAdmin):
    list_display = ('machine','kind','date','hours','service_company')
    search_fields = ('machine__serial_number','kind')
    list_filter = ('kind','service_company')
@admin.register(Claim)
class ClaimAdmin(admin.ModelAdmin):
    list_display = ('machine','failure_date','node','recovery_method','service_company','downtime')
    search_fields = ('machine__serial_number','node','recovery_method')
    list_filter = ('node','recovery_method','service_company')
admin.site.register(Ref)
admin.site.register(Profile)
