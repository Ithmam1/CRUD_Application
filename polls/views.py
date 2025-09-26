from django.shortcuts import render, redirect
from django.http import HttpResponse
from polls.models import Question , Choice
from polls.forms import QuestionForm, ChoiceForm
from django.contrib.auth.decorators import login_required

# Create your views here.


def index(request):

    return render(request, 'polls/index.html')
    # return HttpResponse("Hello, youre at the polls index")
    
@login_required
def question_list(request):
    questions_items = Question.objects.all()
    return render(request, 'polls/question_list.html', {'questions':questions_items})    

@login_required
def question_create(request):
    if request.method =='POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('question_list')
    else:
        form = QuestionForm()
    return render(request, 'polls/question_form.html', {'form' : form})
    

def question_update(request,pk):
    question= Question.objects.get(pk=pk)
    if request.method =='POST':
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            return redirect('question_list')
    else:
        form = QuestionForm(instance=question)
    return render(request, 'polls/question_form.html', {'form' : form})


def question_delete(request,pk):
    question= Question.objects.get(pk=pk)
    if request.method =='POST':
       question.delete()
       return redirect('question_list')
    
    return render(request, 'polls/question_delete.html', {'question' : question})



def choice_list(request):
    choices = Choice.objects.all()
    return render(request, "polls/choice_list.html", {"choices" : choices})


def choice_create(request):
    if request.method == 'POST':
        form = ChoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("choice_list")    
    else:
        form = ChoiceForm()
    return render(request, "polls/choice_form.html" , {'form':form})        


def choice_update(request,pk):
    choices= Choice.objects.get(pk=pk)
    if request.method =='POST':
        form = ChoiceForm(request.POST, instance=choices)
        if form.is_valid():
            form.save()
            return redirect('choice_list')
    else:
        form = ChoiceForm(instance=choices)
    return render(request, 'polls/choice_form.html', {'form' : form})

def choice_delete(request,pk):
    choice = Choice.objects.get(pk=pk)
    if request.method =='POST':
       choice.delete()
       return redirect('choice_list')
    
    return render(request, 'polls/choice_delete.html', {'choice' : choice})
# from django.views import View