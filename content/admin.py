from django.contrib import admin
from .models import Gallery, PageSection, ContactMessage, Notification


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'upload_date')
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'description')
    readonly_fields = ('upload_date',)
    fieldsets = (
        ('Image Information', {
            'fields': ('title', 'image', 'description', 'category')
        }),
        ('Display Settings', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('upload_date',),
            'classes': ('collapse',)
        }),
    )


@admin.register(PageSection)
class PageSectionAdmin(admin.ModelAdmin):
    list_display = ('page_name', 'section_type', 'template_choice', 'order', 'is_active')
    list_filter = ('page_name', 'is_active', 'section_type')
    search_fields = ('page_name', 'section_type')
    ordering = ('page_name', 'order')
    fieldsets = (
        ('Section Information', {
            'fields': ('page_name', 'section_type', 'template_choice', 'order')
        }),
        ('Content', {
            'fields': ('content',),
            'description': 'Enter content as JSON. Example: {"title": "Welcome", "text": "About us", "image": "path/to/image.jpg"}'
        }),
        ('Display Settings', {
            'fields': ('is_active',)
        }),
    )
    
    class Media:
        js = ('admin/js/page_section_helper.js',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'read_at', 'replied_at')
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone', 'subject')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status', {
            'fields': ('status', 'created_at', 'read_at', 'replied_at')
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if change and obj.status == 'read' and not obj.read_at:
            from django.utils import timezone
            obj.read_at = timezone.now()
        super().save_model(request, obj, form, change)


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('notification_type', 'title', 'is_read', 'created_at', 'get_recipients')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'message')
    readonly_fields = ('created_at', 'read_at')
    fieldsets = (
        ('Notification Details', {
            'fields': ('notification_type', 'title', 'message', 'link')
        }),
        ('Recipients', {
            'fields': ('for_admin', 'for_doctor', 'for_receptionist')
        }),
        ('Status', {
            'fields': ('is_read', 'created_at', 'read_at')
        }),
    )
    
    def get_recipients(self, obj):
        recipients = []
        if obj.for_admin:
            recipients.append('Admin')
        if obj.for_doctor:
            recipients.append('Doctor')
        if obj.for_receptionist:
            recipients.append('Receptionist')
        return ', '.join(recipients) if recipients else 'None'
    get_recipients.short_description = 'Recipients'


