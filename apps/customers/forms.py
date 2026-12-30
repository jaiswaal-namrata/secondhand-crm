from django import forms

from .models import CustomerAddress


class CustomerAddressForm(forms.ModelForm):
    class Meta:
        model = CustomerAddress
        fields = (
            "full_name",
            "phone",
            "address_line",
            "city",
            "state",
            "postal_code",
            "country",
            "is_default",
        )
        widgets = {
            "full_name": forms.TextInput(
                attrs={"autocomplete": "name", "placeholder": "Full name"}
            ),
            "phone": forms.TextInput(
                attrs={"autocomplete": "tel", "placeholder": "10-digit phone"}
            ),
            "address_line": forms.TextInput(
                attrs={
                    "autocomplete": "street-address",
                    "placeholder": "House number and street",
                }
            ),
            "city": forms.TextInput(
                attrs={"autocomplete": "address-level2", "placeholder": "City"}
            ),
            "state": forms.TextInput(
                attrs={"autocomplete": "address-level1", "placeholder": "State"}
            ),
            "postal_code": forms.TextInput(
                attrs={
                    "autocomplete": "postal-code",
                    "inputmode": "numeric",
                    "placeholder": "6-digit PIN",
                }
            ),
            "country": forms.TextInput(
                attrs={"autocomplete": "country-name", "placeholder": "Country"}
            ),
        }

    def clean_postal_code(self):
        postal_code = self.cleaned_data["postal_code"].strip()
        if not postal_code.isdigit():
            raise forms.ValidationError("Postal code must contain digits only.")
        return postal_code
