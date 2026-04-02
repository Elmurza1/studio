from django.contrib import admin
from .models import (
    SiteSettings, Statistic, TimelineEvent, FAQ,
    TeamMember, Vacancy,
    Service, ServiceProcess,
    CaseCategory, Case, CaseImage,
    BlogCategory, BlogPost,
    ContactRequest,
)


# Общее ────────────────────────────────────────────────────────────────────

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Основное', {'fields': ('studio_name', 'tagline', 'description', 'founded_year')}),
        ('Контакты', {'fields': ('email', 'phone', 'address')}),
        ('Соцсети', {'fields': ('whatsapp_url', 'instagram_url')}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('label', 'value', 'order')
    list_editable = ('value', 'order')


@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = ('year', 'title', 'order')
    list_editable = ('order',)
    ordering = ('order', 'year')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')


# Команда ──────────────────────────────────────────────────────────────────

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order', 'is_active')
    list_editable = ('order', 'is_active')


@admin.register(Vacancy)
class VacancyAdmin(admin.ModelAdmin):
    list_display = ('title', 'department', 'is_active', 'created_at')
    list_filter = ('is_active', 'department')
    prepopulated_fields = {'slug': ('title',)}


# Услуги ───────────────────────────────────────────────────────────────────

class ServiceProcessInline(admin.TabularInline):
    model = ServiceProcess
    extra = 1
    ordering = ('step_number',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ServiceProcessInline]
    fieldsets = (
        ('Основное', {'fields': ('title', 'slug', 'icon', 'order', 'is_active')}),
        ('Контент', {'fields': ('short_desc', 'full_desc', 'hero_text')}),
        ('SEO', {'fields': ('meta_title', 'meta_description'), 'classes': ('collapse',)}),
    )


# Портфолио ────────────────────────────────────────────────────────────────

@admin.register(CaseCategory)
class CaseCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


class CaseImageInline(admin.TabularInline):
    model = CaseImage
    extra = 1
    ordering = ('order',)


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'client', 'release_year', 'is_featured', 'is_active', 'order')
    list_editable = ('is_featured', 'is_active', 'order')
    list_filter = ('category', 'is_featured', 'is_active')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CaseImageInline]
    fieldsets = (
        ('Основное', {'fields': ('title', 'slug', 'category', 'client', 'tech_stack', 'release_year', 'cover_image')}),
        ('Контент', {'fields': ('short_desc', 'challenge', 'solution', 'result')}),
        ('Настройки', {'fields': ('is_featured', 'is_active', 'order', 'next_case')}),
        ('SEO', {'fields': ('meta_title', 'meta_description'), 'classes': ('collapse',)}),
    )


# Блог ─────────────────────────────────────────────────────────────────────

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'color')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'author', 'is_published', 'published_at')
    list_editable = ('is_published',)
    list_filter = ('category', 'is_published', 'author')
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Основное', {'fields': ('title', 'slug', 'category', 'author', 'cover_image')}),
        ('Контент', {'fields': ('excerpt', 'content', 'read_time')}),
        ('Публикация', {'fields': ('is_published', 'published_at')}),
        ('SEO', {'fields': ('meta_title', 'meta_description'), 'classes': ('collapse',)}),
    )


# Заявки ───────────────────────────────────────────────────────────────────

@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'service', 'created_at', 'is_processed')
    list_editable = ('is_processed',)
    list_filter = ('is_processed', 'service')
    readonly_fields = ('name', 'phone', 'email', 'service', 'message', 'created_at')

    def has_add_permission(self, request):
        return False