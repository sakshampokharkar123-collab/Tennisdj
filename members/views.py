from django.http import HttpResponse


def members(request):
    return HttpResponse("Welcome to The Club")


from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render({},request))

def members(request):
    mymembers = members.objects.all().values()
    template = loader.get_template('firstclub.html')
    context = {
        'mymembers':mymembers,
    }
    return HttpResponse(template.render(context,request)) 

def details(request, id):
    mymember = members.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymember': mymember,
    }
    return HttpResponse(template.render(context, request))

from django.http import HttpResponse
from django.template import loader
from .models import members


def members(request):
    mymembers = members.objects.all().values()
    template = loader.get_template('allmembers.html')
    context = {
        'mymembers':mymembers,
    }
    return HttpResponse(template.render(context,request)) 

def details(request, id):
    mymember = members.objects.get(id=id)
    template = loader.get_template('details.html')
    context = {
        'mymember': mymember,
    }
    return HttpResponse(template.render(context, request))