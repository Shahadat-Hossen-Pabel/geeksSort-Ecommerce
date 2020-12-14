from django.shortcuts import render

# Create your views here.

def myaccount(request):
	template_name = "myaccount/profile.html"
	context = {}
	return render(request, template_name, context)