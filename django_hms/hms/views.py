from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm, DoctorProfileForm, PatientProfileForm
from .models import User, Appointment

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard_redirect')
    else:
        form = CustomUserCreationForm()
    return render(request, 'hms/register.html', {'form': form})

@login_required
def dashboard_redirect(request):
    if request.user.role == 'admin':
        return redirect('admin_dashboard')
    elif request.user.role == 'doctor':
        return redirect('doctor_dashboard')
    else:
        return redirect('patient_dashboard')

@login_required
def admin_dashboard(request):
    if request.user.role != 'admin': return redirect('dashboard_redirect')
    patients_count = User.objects.filter(role='patient').count()
    doctors_count = User.objects.filter(role='doctor').count()
    appointments_count = Appointment.objects.count()
    
    context = {
        'patients_count': patients_count,
        'doctors_count': doctors_count,
        'appointments_count': appointments_count,
    }
    return render(request, 'hms/admin_dashboard.html', context)

@login_required
def doctor_dashboard(request):
    if request.user.role != 'doctor': return redirect('dashboard_redirect')
    appointments = Appointment.objects.filter(doctor=request.user)
    context = {'appointments': appointments}
    return render(request, 'hms/doctor_dashboard.html', context)

@login_required
def patient_dashboard(request):
    if request.user.role != 'patient': return redirect('dashboard_redirect')
    appointments = Appointment.objects.filter(patient=request.user)
    context = {'appointments': appointments}
    return render(request, 'hms/patient_dashboard.html', context)

@login_required
def book_appointment(request):
    if request.user.role != 'patient': return redirect('dashboard_redirect')
    
    from .forms import AppointmentForm
    
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user
            appointment.save()
            return redirect('patient_dashboard')
    else:
        form = AppointmentForm()
        
    return render(request, 'hms/book_appointment.html', {'form': form})

@login_required
def update_appointment_status(request, pk, status):
    if request.user.role != 'doctor': return redirect('dashboard_redirect')
    
    try:
        appointment = Appointment.objects.get(pk=pk, doctor=request.user)
        if status in ['accepted', 'rejected', 'completed']:
            appointment.status = status
            appointment.save()
    except Appointment.DoesNotExist:
        pass
        
    return redirect('doctor_dashboard')
