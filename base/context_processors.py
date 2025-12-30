from base.models import category


def extract_categories(request):
    return {'categories':category.objects.all()}