from django import forms

class FeedbackForm(forms.Form):
    name = forms.CharField(label="Имя", max_length=100, min_length=2)
    email = forms.EmailField(label="Электронная почта")
    subject = forms.CharField(label="Тема обращения", max_length=200)
    message = forms.CharField(label="Текст сообщения", widget=forms.Textarea(attrs={"rows": 5}))

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Имя должно содержать не менее двух символов.")
        return name

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Сообщение должно содержать не менее десяти символов.")
        return message
