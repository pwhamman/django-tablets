from __future__ import unicode_literals

# Django
from django.urls import include, path
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.contrib import admin
from django.views.generic import TemplateView

# Local Apps
from core.views import DummyView


admin.autodiscover()

urlpatterns = [
    path('admin/', admin.site.urls),
    path('jinja-parent/', TemplateView.as_view(template_name="Jinja 2 Parent"), name="jinja2-parent"),
    path('jinja-child/', TemplateView.as_view(template_name="Jinja 2 Child"), name="jinja2-child"),
    path('jinja-file/', TemplateView.as_view(template_name="marco.jinja"), name="marco"),
    path('django-template/', TemplateView.as_view(template_name="polo.html"), name="django-template"),
    path('for-reversing-in-templates/<int:pk>/', DummyView.as_view(), name="dummy-view")
]

urlpatterns += staticfiles_urlpatterns()
