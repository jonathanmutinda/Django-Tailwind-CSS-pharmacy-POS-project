from django import forms
from .models import Category


class CategoryForm(forms.ModelForm):

    class Meta:
        model = Category

        fields = [
            'name',
            'description',
            'domain',
            'tax_code',
            'parent',
            'is_active',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-2 focus:ring-emerald-100',
                'placeholder': 'e.g. Prescription Medicines',
            }),

            'description': forms.Textarea(attrs={
                'class': 'w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-2 focus:ring-emerald-100',
                'placeholder': 'Describe what products belong to this category...',
                'rows': 4,
            }),

            'domain': forms.Select(attrs={
                'class': 'w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-2 focus:ring-emerald-100',
            }),

            'tax_code': forms.TextInput(attrs={
                'class': 'w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-2 focus:ring-emerald-100',
                'placeholder': 'Enter tax code (optional)',
            }),

            'parent': forms.Select(attrs={
                'class': 'w-full rounded-xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-700 outline-none transition focus:border-emerald-500 focus:bg-white focus:ring-2 focus:ring-emerald-100',
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'h-4 w-4 rounded border-slate-300 text-emerald-600 focus:ring-emerald-500',
            }),
        }