from django.shortcuts import render
from .forms import UserRegisterForm
from django.shortcuts import redirect
from django.contrib.auth import logout

# Create your views here.
def register(request):
    if request.method == 'POST':

        # Handle registration logic here
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect to a success page or login page
        return redirect("login")  # Replace 'login' with your login URL name
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    # Handle logout logic here
    logout(request)
    return redirect("login")  # Replace 'login' with your login URL name
    
    