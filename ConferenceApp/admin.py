from django.contrib import admin
from .models import Conference,Submission

# Register your models here.
admin.site.site_header = "conference management admin 25/26"
admin.site.site_title = "conference dashboard"
admin.site.index_title = "conference management"
#admin.site.register(Conference)
#admin.site.register(Submission,AdminSubmission)
class submissionInline(admin.TabularInline):
    model = Submission
    extra = 1
    readonly_fields = ('submission_id', )
    

@admin.register(Conference)
class AdminPerso(admin.ModelAdmin):
    list_display = ('name', 'theme', 'location', 'start_date', 'end_date',"duration")
    ordering = ('-start_date',)
    list_filter = ('theme',)
    search_fields = ('name', 'location')
    fieldsets = (
        ("information general",{
            "fields":("name","theme","decription")

        }),
        ("logistics" , {
            "fields":("location","start_date","end_date")
        })


    )
    readonly_fields= ("conference_id",)
    date_hierarchy = 'start_date'
    inlines = [submissionInline]
    def duration(self,objet):
        if objet.start_date and objet.end_date:
            return (objet.end_date - objet.start_date).days
        return "RAS"
    duration.short_description = "Duration (days)"

@admin.action(description="Mark selected submissions as payed")
def mark_as_payed(modeladmin, request, queryset):
    queryset.update(payed=True)


def mark_as_accepted(modeladmin, request, queryset):
    queryset.update(status='accepted')

@admin.register(Submission)
class AdminSubmission(admin.ModelAdmin):
    list_display = ('title', 'conference', 'submission_date', 'status','payed','short_abstract')
    actions = [mark_as_payed, mark_as_accepted]
    list_filter = ('status', 'conference')
    search_fields = ('title', 'author__username')
    ordering = ('-submission_date',)
    def short_abstract(self, obj):
        return obj.abstract[:50] + ('...' if len(obj.abstract) > 50 else '')
    
    




