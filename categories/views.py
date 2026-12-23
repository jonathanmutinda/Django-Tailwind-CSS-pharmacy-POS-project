
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from .forms import CategoryForm
from .models import Category


@login_required
def category_list(request):

    total_categories = Category.objects.count()
    active_categories = Category.objects.filter(is_active=True).count()
    inactive_categories = Category.objects.filter(is_active=False).count()

    category_queryset = Category.objects.all()

    search_query = request.GET.get('q', '').strip()

    if search_query:
        category_queryset = category_queryset.filter(
            Q(name__icontains=search_query) |
            Q(code__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    domain = request.GET.get('domain', '')

    if domain in ['pharmacy', 'retail', 'both']:
        category_queryset = category_queryset.filter(domain=domain)

    status = request.GET.get('status', '')

    if status == 'active':
        category_queryset = category_queryset.filter(is_active=True)
    elif status == 'inactive':
        category_queryset = category_queryset.filter(is_active=False)

    paginator = Paginator(category_queryset, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'categories': page_obj.object_list,
        'page_obj': page_obj,
        'total_categories': total_categories,
        'active_categories': active_categories,
        'inactive_categories': inactive_categories,
        'active_menu': 'categories',
    }

    return render(request, 'categories/category_list.html', context)


@login_required
def category_create(request):

    if request.method == 'POST':
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('category_list')

    else:
        form = CategoryForm()

    context = {
        'form': form,
        'active_menu': 'categories',
    }

    return render(request, 'categories/category_form.html', context)


@login_required
def category_update(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)

        if form.is_valid():
            form.save()
            return redirect('category_list')

    else:
        form = CategoryForm(instance=category)

    context = {
        'form': form,
        'category': category,
        'active_menu': 'categories',
    }

    return render(request, 'categories/category_edit.html', context)


@login_required
def category_delete(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == 'POST':
        category.delete()
        return redirect('category_list')

    context = {
        'category': category,
        'active_menu': 'categories',
    }

    return render(request, 'categories/category_confirm_delete.html', context)
