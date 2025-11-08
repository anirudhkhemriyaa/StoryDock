from django.shortcuts import render , redirect
from .models import Tweet , User
from .forms import TweetForm , UserRegistrationForm
from django.shortcuts import get_object_or_404 
from django.contrib.auth.decorators import login_required
from django.contrib import messages   
from django.contrib.auth import  authenticate , logout
# Create your views here.

def My_blogs(request , profile_id ):
    profile=get_object_or_404( User , id=profile_id)
    blogs = Tweet.objects.filter(user=profile)
    return render(request , 'my_blogs.html' , {'profile':profile , 'blogs':blogs} )


def tweet_list(request):
    field=request.GET.get('field' , 'All')
    tweets=Tweet.objects.all().order_by('-created_at')
    if field != 'All':
        tweets=tweets.filter(field__exact=field)

    context = {
        'tweets': tweets,
        'selected_category': field,
    }
    return render(request , 'tweet_list.html', context)

@login_required
def tweet_create(request):
    if request.method == 'POST':
        form=TweetForm(request.POST , request.FILES)
        if form.is_valid():
            tweet=form.save(commit=False)
            tweet.user=request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form = TweetForm()

    return render(request , 'tweet_form.html' , {'form':form})




@login_required
def tweet_edit(request , tweet_id):
    tweet=get_object_or_404(Tweet , pk=tweet_id , user=request.user)
    if request.method=='POST':
        form=TweetForm(request.POST , request.FILES , instance=tweet)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user=request.user
            tweet.save()
            return redirect('tweet_list')
    else:
        form=TweetForm(instance=tweet)

    return render(request , 'tweet_form.html' , {'form':form})




@login_required
def tweet_delete(request , tweet_id):
    tweet=get_object_or_404(Tweet , pk=tweet_id , user=request.user)
    if(request.method=='POST'):
        tweet.delete()
        return redirect('tweet_list')
    return render(request , 'tweet_confirm_delete.html' , {'tweet':tweet})



def register(request):
    if request.method=='POST':
        form =UserRegistrationForm(request.POST)
        if form.is_valid():
            user=form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            # login(request , user)
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request , 'registration/register.html', {'form':form} )



def login(request):
    if request.method=='POST':
        Username=request.POST.get('username')
        password=request.POST.get('password')

        user = authenticate(request , username=Username , password=password)

        if user is not None:
            return redirect('')
        else:
            return redirect('login')
        

    return render(request , "registration/login.html")


def logout_user(request):
    logout(request)
    return redirect('login')


def view_blog(request , tweet_id):
    tweet=Tweet.objects.get( id=tweet_id)
    return render(request , "view_blog.html" , {'tweet':tweet})


def like(request , tweet_id):
    tweet=get_object_or_404(Tweet , id=tweet_id)
    if tweet.like.filter(id = request.user.id):
        tweet.like.remove(request.user)
    else:
        tweet.like.add(request.user)

    return render(request , "view_blog.html" ,{'tweet':tweet})