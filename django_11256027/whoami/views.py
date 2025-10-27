from django.shortcuts import render
from django.http import HttpResponse

def whoami_view(request):
    content = """台北商業大學

五專資管科

11256027

黃楷恩"""
    return HttpResponse(content, content_type='text/plain; charset=utf-8')