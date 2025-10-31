from django.contrib import admin
from .models import RecordEntry, RecordImage


class RecordImageInline(admin.TabularInline):
    model = RecordEntry.images.through
    extra = 1
    verbose_name = "Image"
    verbose_name_plural = "Images"


@admin.register(RecordEntry)
class RecordEntryAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_approved',
                    'approved_by', 'created_at', 'updated_at']
    list_filter = ['is_approved', 'created_at', 'updated_at']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    filter_horizontal = ['images']
    list_editable = ['is_approved']

    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'preview_image')
        }),
        ('Images', {
            'fields': ('images',)
        }),
        ('Approval Status', {
            'fields': ('is_approved', 'approved_by')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if obj.is_approved and not obj.approved_by:
            obj.approved_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(RecordImage)
class RecordImageAdmin(admin.ModelAdmin):
    list_display = ['id', 'image', 'created_at']
    readonly_fields = ['created_at']
