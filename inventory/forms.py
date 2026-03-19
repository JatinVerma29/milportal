from django import forms
from .models import Equipment

class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['name','category','manufacturer','year_inducted','status','quantity','description','specs','image']
        widgets = {
            'specs': forms.Textarea(attrs={'rows':3, 'placeholder':'JSON specs, e.g. {"caliber":"5.56mm"}'}),
        }
