from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Application
from .forms import ApplicationForm
from django.db.models import Q


 

# Create your views here.
@login_required
@login_required
def dashboard(request):
    user_applications = Application.objects.filter(owner=request.user)

    counts = []
    for value, label in Application.Status.choices:
        counts.append({
            'label': label,
            'count': user_applications.filter(status=value).count(),
        })

    applications = user_applications

    status = request.GET.get('status')
    if status:
        applications = applications.filter(status=status)

    query = request.GET.get('q')
    if query:
        applications = applications.filter(
            Q(company__icontains=query) | Q(role__icontains=query)
        )

    context = {
        'applications': applications,
        'counts': counts,
        'statuses': Application.Status.choices,
        'selected_status': status,
        'query': query,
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
