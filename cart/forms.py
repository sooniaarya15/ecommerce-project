from django import forms

PRODUCT_QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 10)]

class CartAddProductForm(forms.Form):
    # Quantity badhane ke liye dropdown
    quantity = forms.TypedChoiceField(choices=PRODUCT_QUANTITY_CHOICES, coerce=int, label="Qty")
    # Yeh field batayega ki purani quantity mein plus karna hai ya nayi quantity se replace karna hai
    override = forms.BooleanField(required=False, initial=False, widget=forms.HiddenInput)