from django.contrib import admin
from base.models import category,Articles
# Register your models here.


class CategoryAdmin(admin.ModelAdmin):
    list_display=['category_name','created_at']


class ArticleAdmin(admin.ModelAdmin):
    list_display=['title','author','category','updated_at','status','is_trending']
    prepopulated_fields={
        'slug':('title',)
    }

admin.site.register(category,CategoryAdmin)

admin.site.register(Articles,ArticleAdmin)





