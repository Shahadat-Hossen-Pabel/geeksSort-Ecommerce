from .models import SiteLogoAndTitle

def site_settings(request):
	return {'site_title': SiteLogoAndTitle.objects.last()}