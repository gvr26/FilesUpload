from django.shortcuts import render
from .forms import *
from .models import *

# Create your views here.
def Home(request):
    return render(request, 'profiles/home.html')

def Upload_Profile(request):
    r = None
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():           
            r = form.save()        
    else:
        form = ProfileForm()        
    return render(request, "profiles/profile.html", {'form':form, 'obj': r})

def Search_Profile(request):
    row = None
    if request.method == 'POST':
        form = SearchForm(request.POST)
        if form.is_valid():
            pid = form.cleaned_data['profile_id']
            row = profiles.objects.get(id=pid)           
    else:
        form = SearchForm()        
    return render(request, "profiles/search.html", {'form':form, 'row': row})


def Delete_Profile(request):
    profile = None
    message = ""

    if request.method == "POST":

        # 🔍 SEARCH ACTION
        if 'search' in request.POST:
            search_form = ProfileSearchForm(request.POST)

            if search_form.is_valid():
                profileid = search_form.cleaned_data['profileid']
                profile = Profile.objects.filter(profileid=profileid).first()

                if not profile:
                    message = "Profile not found"

        # 🗑 DELETE ACTION
        elif 'confirm_delete' in request.POST:
            profileid = request.POST.get('profileid')
            profile = Profile.objects.filter(profileid=profileid).first()

            if profile:
                profile.photo.delete(save=False)
                profile.document.delete(save=False)
                profile.delete()
                message = "Profile deleted successfully ✔"
                profile = None

            search_form = ProfileSearchForm()

        else:
            search_form = ProfileSearchForm()

    else:
        search_form = ProfileSearchForm()

    return render(request, 'profile_delete.html', {
        'search_form': search_form,
        'profile': profile,
        'message': message
    })

