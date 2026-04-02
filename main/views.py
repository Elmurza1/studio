import json

from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views import View
from django.views.generic import TemplateView

from .models import (
    BlogCategory, BlogPost,
    Case, CaseCategory,
    ContactRequest, FAQ,
    Service, SiteSettings,
    Statistic, TeamMember,
    TimelineEvent, Vacancy,
)


class IndexView(TemplateView):
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['statistics'] = Statistic.objects.all().order_by('order')
        ctx['faqs'] = FAQ.objects.filter(is_active=True).order_by('order')
        ctx['timeline_events'] = TimelineEvent.objects.all().order_by('order', 'year')
        ctx['featured_cases'] = Case.objects.filter(is_featured=True, is_active=True)
        ctx['services'] = Service.objects.filter(is_active=True).order_by('order')
        ctx['team'] = TeamMember.objects.filter(is_active=True).order_by('order')
        return ctx


class AboutView(TemplateView):
    """
    Вью для строницы о нос
    """
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['site'] = SiteSettings.objects.first()
        ctx['team'] = TeamMember.objects.filter(is_active=True)
        return ctx


class ServiceListView(TemplateView):
    template_name = 'services/list.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['services'] = Service.objects.filter(is_active=True).order_by('order')
        return ctx


class ServiceDetailView(View):
    def get(self, request, slug):
        service = get_object_or_404(Service, slug=slug, is_active=True)
        steps = service.process_steps.all()
        return render(request, 'services/detail.html', {'service': service, 'steps': steps})


class CaseListView(View):
    def get(self, request):
        cases = Case.objects.filter(is_active=True)
        categories = CaseCategory.objects.all()
        category_slug = request.GET.get('category')
        if category_slug:
            cases = cases.filter(category__slug=category_slug)
        return render(request, 'portfolio/list.html', {
            'cases': cases,
            'categories': categories,
            'current_category': category_slug,
        })


class CaseDetailView(View):
    def get(self, request, slug):
        case = get_object_or_404(Case, slug=slug, is_active=True)
        return render(request, 'portfolio/detail.html', {'case': case})


class BlogListView(View):
    paginate_by = 9

    def get(self, request):
        posts = BlogPost.objects.filter(
            is_published=True).order_by('-published_at')
        categories = BlogCategory.objects.all()
        category_slug = request.GET.get('category')
        if category_slug:
            posts = posts.filter(category__slug=category_slug)
        paginator = Paginator(posts, self.paginate_by)
        page_obj = paginator.get_page(request.GET.get('page', 1))
        return render(request, 'blog/list.html', {
            'page_obj': page_obj,
            'categories': categories,
            'current_category': category_slug,
        })


class BlogDetailView(View):
    def get(self, request, slug):
        post = get_object_or_404(BlogPost, slug=slug, is_published=True)
        next_post = None
        if post.published_at:
            next_post = (
                BlogPost.objects
                .filter(is_published=True, published_at__gt=post.published_at)
                .order_by('published_at')
                .first()
            )
        return render(request, 'blog/detail.html', {'post': post, 'next_post': next_post})


class TeamView(TemplateView):
    template_name = 'team/index.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['members'] = TeamMember.objects.filter(is_active=True).order_by('order')
        return ctx


class VacancyListView(TemplateView):
    template_name = 'team/vacancies.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['vacancies'] = Vacancy.objects.filter(is_active=True).order_by('-created_at')
        return ctx


class VacancyDetailView(View):
    def get(self, request, slug):
        vacancy = get_object_or_404(Vacancy, slug=slug, is_active=True)
        other_vacancies = Vacancy.objects.filter(is_active=True).exclude(slug=slug)[:3]
        return render(
            request, 'team/vacancy_detail.html',
            {'vacancy': vacancy, 'other_vacancies': other_vacancies}
        )


def contact_submit(request):
    if request.method != 'POST':
        return JsonResponse({'status': 'error', 'errors': {'method': 'Method not allowed'}}, status=405)

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, ValueError):
        return JsonResponse({'status': 'error', 'errors': {'body': 'Invalid JSON'}}, status=400)

    name = data.get('name', '').strip()
    if not name:
        return JsonResponse({'status': 'error', 'errors': {'name': 'Имя обязательно'}})

    service = None
    service_id = data.get('service_id')
    if service_id:
        service = Service.objects.filter(pk=service_id).first()

    ContactRequest.objects.create(
        name=name,
        phone=data.get('phone', ''),
        email=data.get('email', ''),
        service=service,
        message=data.get('message', ''),
    )
    return JsonResponse({'status': 'ok'})
