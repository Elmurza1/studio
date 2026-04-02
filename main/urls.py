from django.urls import path

from .views import (
    AboutView, BlogDetailView, BlogListView,
    CaseDetailView, CaseListView, IndexView,
    ServiceDetailView, ServiceListView,
    TeamView, VacancyDetailView, VacancyListView,
    contact_submit,
)

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('about/', AboutView.as_view(), name='about'),
    path('services/', ServiceListView.as_view(), name='service-list'),
    path('services/<slug:slug>/', ServiceDetailView.as_view(), name='service-detail'),
    path('cases/', CaseListView.as_view(), name='case-list'),
    path('cases/<slug:slug>/', CaseDetailView.as_view(), name='case-detail'),
    path('blog/', BlogListView.as_view(), name='blog-list'),
    path('blog/<slug:slug>/', BlogDetailView.as_view(), name='blog-detail'),
    path('team/', TeamView.as_view(), name='team'),
    path('vacancies/', VacancyListView.as_view(), name='vacancy-list'),
    path('vacancies/<slug:slug>/', VacancyDetailView.as_view(), name='vacancy-detail'),
    path('contact/', contact_submit, name='contact-submit'),
]
