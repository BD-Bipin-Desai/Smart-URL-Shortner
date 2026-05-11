from django import forms


class URLForm(forms.Form):

    original_url = forms.URLField(
        label='',
        widget=forms.URLInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your long URL'
        })
    )

    custom_code = forms.CharField(
        required=False,
        max_length=20,
        label='',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Custom short URL (optional)'
        })
    )