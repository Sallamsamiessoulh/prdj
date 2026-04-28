from django.shortcuts import render, get_object_or_404, redirect
from .models import Employe
from .forms import EmployeForm
from django.db.models import Avg, Max, Min, Count

def liste(request):
    q = request.GET.get('q', '')
    employes = Employe.objects.filter(nom__icontains=q) | Employe.objects.filter(prenom__icontains=q) if q else Employe.objects.all()
    return render(request, 'employes/liste.html', {'employes': employes, 'q': q})

def ajouter(request):
    form = EmployeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste')
    return render(request, 'employes/form.html', {'form': form, 'titre': 'Ajouter un employé'})

def modifier(request, pk):
    emp = get_object_or_404(Employe, pk=pk)
    form = EmployeForm(request.POST or None, instance=emp)
    if form.is_valid():
        form.save()
        return redirect('liste')
    return render(request, 'employes/form.html', {'form': form, 'titre': 'Modifier un employé'})

def supprimer(request, pk):
    emp = get_object_or_404(Employe, pk=pk)
    if request.method == 'POST':
        emp.delete()
        return redirect('liste')
    return render(request, 'employes/confirm_delete.html', {'emp': emp})

