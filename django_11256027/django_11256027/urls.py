from django.contrib import admin
from django.urls import path
from whoami.views import whoami_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('whoamI/', whoami_view, name='whoami'),
]