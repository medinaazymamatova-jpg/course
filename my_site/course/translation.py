from .models import *
from modeltranslation.translator import TranslationOptions,register

@register(NetworkTeacher)
class ProductTranslationOptions(TranslationOptions):
    fields = ('network_name', )

@register(NetworkStudent)
class ProductTranslationOptions(TranslationOptions):
    fields = ('network_name', )

@register(Category)
class ProductTranslationOptions(TranslationOptions):
    fields = ('category_name', )

@register(SubCategory)
class ProductTranslationOptions(TranslationOptions):
    fields = ('subcategory_name', )

@register(Language)
class ProductTranslationOptions(TranslationOptions):
    fields = ('language_name', )

@register(Course)
class ProductTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description' )

@register(Chapter)
class ProductTranslationOptions(TranslationOptions):
    fields = ('chapter_name', )

@register(Lesson)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'content' )

@register(Assignment)
class ProductTranslationOptions(TranslationOptions):
    fields = ('assignment_name', 'description')

@register(Exam)
class ProductTranslationOptions(TranslationOptions):
    fields = ('exam_name', )

@register(Question)
class ProductTranslationOptions(TranslationOptions):
    fields = ('question_name', )

@register(Option)
class ProductTranslationOptions(TranslationOptions):
    fields = ('option_name', )