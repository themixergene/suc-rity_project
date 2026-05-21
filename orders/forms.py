from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Row, Column, Submit

class CheckoutForm(forms.Form):
    full_name = forms.CharField(max_length=200)
    email = forms.EmailField()
    address = forms.CharField(max_length=300)
    city = forms.CharField(max_length=100)
    postal_code = forms.CharField(max_length=20)
    country = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=20)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            'full_name',
            'email',
            'address',
            Row(
                Column('city', css_class='col-md-6'),
                Column('postal_code', css_class='col-md-6'),
            ),
            Row(
                Column('country', css_class='col-md-6'),
                Column('phone', css_class='col-md-6'),
            ),
            Submit('submit', 'Place Order', css_class='btn btn-success btn-lg w-100 mt-3'),
        )
