from django.contrib import admin

from .models import Question,StaticFileTest

class QuestionAdmin(admin.ModelAdmin):
    list_display=('question_text', 'pub_date','Description')
    search_fields=('question_text',)
    list_filter = ('pub_date',)

admin.site.register(Question,QuestionAdmin)

admin.site.register(StaticFileTest)    

