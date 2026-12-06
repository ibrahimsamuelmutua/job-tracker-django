from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Application
from .forms import ApplicationForm


 

# Create your views here.



@login_required
def dashboard(request):
    applications = Application.objects.filter(owner=request.user)

    status = request.GET.get('status')
    if status:
        applications = applications.filter(status=status)

    context = {
        'applications': applications,
        'statuses': Application.Status.choices,
        'selected_status': status,
    }
    return render(request, 'tracker/dashboard.html', context)


def register(request):
    if request.method == 'POST':
        form =  UserCreationForm(request.POST)
        if form.is_valid():
            user =form.save()
            login(request, user)
            return redirect('tracker:dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'tracker/register.html',{'form':form})

@login_required
def application_create(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.owner = request.user
            application.save()
            return redirect('tracker:dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'tracker/application_form.html', {'form': form})

@login_required
def application_update(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            return redirect('tracker:dashboard')
    else:
        form = ApplicationForm(instance=application)
    return render(request, 'tracker/application_form.html', {'form': form})


@login_required
def application_delete(request, pk):
    application = get_object_or_404(Application, pk=pk, owner=request.user)
    if request.method == 'POST':
        application.delete()
        return redirect('tracker:dashboard')
    return render(request, 'tracker/application_confirm_delete.html', {'application': application})
