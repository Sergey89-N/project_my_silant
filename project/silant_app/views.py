
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Machine, ServiceEvent, Claim

def _role(user):
    if not user.is_authenticated:
        return 'GUEST'
    prof = getattr(user, 'profile', None)
    return prof.role if prof else 'CLIENT'

def dashboard(request):
    return render(request, 'service/dashboard.html', {})

def public_search(request):
    q = request.GET.get('q', '').strip()
    machine = None
    not_found = False
    if q:
        try:
            machine = Machine.objects.get(serial_number=q)
        except Machine.DoesNotExist:
            not_found = True
    return render(request, 'service/public_search.html', {
        'q': q, 'machine': machine, 'not_found': not_found,
    })

@login_required
def machine_list(request):
    role = _role(request.user)
    qs = Machine.objects.all()
    if role == 'CLIENT':
        qs = qs.filter(client=request.user)
    elif role == 'SERVICE':
        qs = qs.filter(service_company=request.user)
    filters = {
        'model': request.GET.get('model', ''),
        'engine_model': request.GET.get('engine_model', ''),
        'transmission_model': request.GET.get('transmission_model', ''),
        'steer_axle_model': request.GET.get('steer_axle_model', ''),
        'drive_axle_model': request.GET.get('drive_axle_model', ''),
    }
    if filters['model']: qs = qs.filter(model__icontains=filters['model'])
    if filters['engine_model']: qs = qs.filter(engine_model__icontains=filters['engine_model'])
    if filters['transmission_model']: qs = qs.filter(transmission_model__icontains=filters['transmission_model'])
    if filters['steer_axle_model']: qs = qs.filter(steer_axle_model__icontains=filters['steer_axle_model'])
    if filters['drive_axle_model']: qs = qs.filter(drive_axle_model__icontains=filters['drive_axle_model'])
    return render(request, 'service/machine_list.html', {'machines': qs, 'filters': filters})

@login_required
def machine_detail(request, pk):
    role = _role(request.user)
    machine = get_object_or_404(Machine, pk=pk)
    if role == 'CLIENT' and machine.client_id != request.user.id:
        return render(request, 'service/forbidden.html', status=403)
    if role == 'SERVICE' and machine.service_company_id != request.user.id:
        return render(request, 'service/forbidden.html', status=403)
    return render(request, 'service/machine_detail.html', {'machine': machine})

@login_required
def service_list(request):
    role = _role(request.user)
    qs = ServiceEvent.objects.select_related('machine').all()
    if role == 'CLIENT':
        qs = qs.filter(machine__client=request.user)
    elif role == 'SERVICE':
        qs = qs.filter(Q(service_company=request.user) | Q(machine__service_company=request.user))
    kind = request.GET.get('kind', '')
    serial = request.GET.get('serial', '')
    company = request.GET.get('company', '')
    if kind: qs = qs.filter(kind__icontains=kind)
    if serial: qs = qs.filter(machine__serial_number__icontains=serial)
    if company: qs = qs.filter(Q(service_company__username__icontains=company) | Q(service_company__first_name__icontains=company) | Q(service_company__last_name__icontains=company))
    return render(request, 'service/service_list.html', {'events': qs, 'filters': {'kind': kind, 'serial': serial, 'company': company}})

@login_required
def claim_list(request):
    role = _role(request.user)
    qs = Claim.objects.select_related('machine').all()
    if role == 'CLIENT':
        qs = qs.filter(machine__client=request.user)
    elif role == 'SERVICE':
        qs = qs.filter(Q(service_company=request.user) | Q(machine__service_company=request.user))
    node = request.GET.get('node', '')
    method = request.GET.get('method', '')
    company = request.GET.get('company', '')
    if node: qs = qs.filter(node__icontains=node)
    if method: qs = qs.filter(recovery_method__icontains=method)
    if company: qs = qs.filter(Q(service_company__username__icontains=company) | Q(service_company__first_name__icontains=company) | Q(service_company__last_name__icontains=company))
    return render(request, 'service/claim_list.html', {'claims': qs, 'filters': {'node': node, 'method': method, 'company': company}})
