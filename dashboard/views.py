from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from inventory.models import Equipment


@login_required
def dashboard(request):
    """Main dashboard showing category stats and recent equipment."""
    qs = Equipment.objects.all()

    # Category-wise total quantities
    categories = qs.values_list('category', flat=True).distinct()
    category_data = {
        c: qs.filter(category=c).aggregate(total=Sum('quantity'))['total'] or 0
        for c in categories
    }

    # Latest 6 equipment entries
    recent_equipment = qs.order_by('-id')[:6]

    context = {
        'category_data': category_data,
        'recent_equipment': recent_equipment,
    }
    return render(request, 'dashboard/dashboard.html', context)


@login_required
def reports(request):
    """Reports section placeholder."""
    return render(request, 'dashboard/reports.html')


@login_required
def analytics(request):
    """Analytics section placeholder."""
    return render(request, 'dashboard/analytics.html')
