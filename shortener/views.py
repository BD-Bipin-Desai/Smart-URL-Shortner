from django.http import request
from django.shortcuts import render, redirect, get_object_or_404
from .forms import URLForm
from .models import URL
from django.contrib.auth.decorators import login_required

def home(request):
    short_url = None

    if request.method == 'POST':
        form = URLForm(request.POST)

        if form.is_valid():
            original_url = form.cleaned_data['original_url']
            custom_code = form.cleaned_data['custom_code']

            # Check if URL already exists
            existing_url = URL.objects.filter(
                original_url=original_url
            ).first()

            # Return old short URL
            if existing_url:
                short_code = existing_url.short_code

            else:
                # Logged-in user entered custom code
                if request.user.is_authenticated and custom_code:

                    # Check if custom code already exists
                    code_exists = URL.objects.filter(
                        short_code=custom_code
                    ).exists()

                    if code_exists:

                        return render(request,
                            'shortener/home.html',
                            {
                                'form': form,
                                'error':
                                'Custom URL already taken'
                            }
                        )

                    short_code = custom_code

                # Guest user OR no custom code
                else:
                    short_code = URL.generate_short_code()

                # Save URL
                URL.objects.create(
                    user=request.user if request.user.is_authenticated else None,
                    original_url=original_url,
                    short_code=short_code
                )

            short_url = request.build_absolute_uri('/') + short_code

    else:
        form = URLForm()

    return render(request, 'shortener/home.html', {
        'form': form,
        'short_url': short_url
    })


def redirect_url(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)

    url_obj.clicks += 1
    url_obj.save()

    return redirect(url_obj.original_url)

@login_required
def dashboard(request):

    user_urls = URL.objects.filter(
        user=request.user
    ).order_by('-created_at')

    total_urls = user_urls.count()

    total_clicks = sum(
        url.clicks for url in user_urls
    )

    context = {
        'user_urls': user_urls,
        'total_urls': total_urls,
        'total_clicks': total_clicks,
    }

    return render(request, 'shortener/dashboard.html', context)