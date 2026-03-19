from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from django.shortcuts import render
from django.db.models import Count, Q
from .models import Equipment
from .forms import EquipmentForm
import json


# 🔹 LIST VIEW
class EquipmentListView(LoginRequiredMixin, ListView):
    model = Equipment
    template_name = 'inventory/equipment_list.html'
    context_object_name = 'equipments'

    def get_queryset(self):
        queryset = Equipment.objects.all()

        # SEARCH
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(name__icontains=q)

        # CATEGORY
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category__iexact=category)

        # STATUS
        status = self.request.GET.get('status')
        if status == 'critical':
            queryset = queryset.filter(quantity__lte=10)
        elif status == 'low':
            queryset = queryset.filter(quantity__gt=10, quantity__lte=50)
        elif status == 'available':
            queryset = queryset.filter(quantity__gt=50)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        categories = Equipment.objects.values_list('category', flat=True).distinct()
        context['categories'] = [c for c in categories if c]
        return context


# 🔹 DETAIL VIEW (THIS WAS MISSING ❌)
class EquipmentDetailView(LoginRequiredMixin, DetailView):
    model = Equipment
    template_name = 'inventory/equipment_detail.html'


# 🔹 CREATE
class EquipmentCreateView(LoginRequiredMixin, CreateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'inventory/equipment_form.html'
    success_url = reverse_lazy('inventory:equipment_list')


# 🔹 UPDATE
class EquipmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'inventory/equipment_form.html'
    success_url = reverse_lazy('inventory:equipment_list')


# 🔹 DELETE
class EquipmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Equipment
    template_name = 'inventory/equipment_confirm_delete.html'
    success_url = reverse_lazy('inventory:equipment_list')


# 🔹 DASHBOARD
@login_required
def dashboard(request):
    equipments = Equipment.objects.all()

    total_equipment = equipments.count()
    active_units = equipments.filter(Q(status__icontains="active")).count()
    maintenance_due = equipments.filter(status__icontains="maintenance").count()

    category_data = (
        equipments.values('category')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    categories = [item['category'] for item in category_data if item['category']]
    category_counts = [item['total'] for item in category_data if item['category']]

    context = {
        'total_equipment': total_equipment,
        'active_units': active_units,
        'maintenance_due': maintenance_due,
        'categories_json': json.dumps(categories),
        'category_counts_json': json.dumps(category_counts),
    }

    return render(request, 'inventory/dashboard.html', context)



# 🔹 ABOUT PAGE
def about(request):
    return render(request, 'inventory/about.html')