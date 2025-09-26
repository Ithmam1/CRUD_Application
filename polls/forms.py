from django import forms
from polls.models import Question, Choice

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['question_text','Description','pub_date']


class ChoiceForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ['question','choice_text', 'votes']
        widgets = {
            'question' : forms.Select(),
            'choice_text' : forms.TextInput(attrs={'min': 0}),
        }

