from django.shortcuts import render, redirect, get_object_or_404
from .models import Advertisement
from .forms import AdvertisementForm


def ads_list(request):
    ads = Advertisement.objects.all()
    return render(request, 'ads.html', {'ads': ads})


def edit_ad(request, pk):
    ad = get_object_or_404(Advertisement, pk=pk)
    if request.method == 'POST':
        form = AdvertisementForm(request.POST, instance=ad)
        if form.is_valid():
            form.save()
            return redirect('ads')
    else:
        form = AdvertisementForm(instance=ad)
    return render(request, 'edit.html', {'form': form})
