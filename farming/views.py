from django.shortcuts import render
from .models import SensorData
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

def dashboard(request):
    sensor_data = SensorData.objects.order_by('-created_at').first()
    return render(request, 'dashboard.html', {
        'sensor_data': sensor_data
    })
@login_required(login_url='/login/')
def robot(request):
    return render(request, 'robot.html')
@login_required(login_url='/login/')
def monitoring(request):
    sensor_data = SensorData.objects.order_by('-created_at').first()
    return render(request, 'monitoring.html', {
        'sensor_data': sensor_data
    })
@login_required(login_url='/login/')
def about(request):
    return render(request, 'about.html')
@login_required(login_url='/login/')
def crop_recommendation(request):
    recommendation = None

    if request.method == 'POST':
        soil_type = request.POST.get('soil_type')
        season = request.POST.get('season')

        if soil_type == 'Black Soil':
            recommendation = 'Cotton, Wheat, Soybean'
        elif soil_type == 'Red Soil':
            recommendation = 'Groundnut, Millets, Pulses'
        elif soil_type == 'Alluvial Soil':
            recommendation = 'Rice, Sugarcane, Maize'
        elif soil_type == 'Sandy Soil':
            recommendation = 'Groundnut, Watermelon, Millets'

        return render(request, 'crop.html', {
            'recommendation': recommendation,
            'soil_type': soil_type,
            'season': season
        })

    return render(request, 'crop.html')
@login_required(login_url='/login/')
def weather(request):
    return render(request, 'weather.html')
@login_required(login_url='/login/')
def fertilizer(request):
    recommendation = None

    if request.method == 'POST':
        crop = request.POST.get('crop')
        soil = request.POST.get('soil')

        if crop == 'Rice':
            recommendation = 'Nitrogen, Phosphorus and Potassium (NPK)'
        elif crop == 'Wheat':
            recommendation = 'Nitrogen and Phosphorus'
        elif crop == 'Cotton':
            recommendation = 'Balanced NPK fertilizer'
        elif crop == 'Groundnut':
            recommendation = 'Phosphorus and Potassium'
        elif crop == 'Maize':
            recommendation = 'Nitrogen, Phosphorus and Potassium (NPK)'

        return render(request, 'fertilizer.html', {
            'recommendation': recommendation,
            'crop': crop,
            'soil': soil
        })

    return render(request, 'fertilizer.html')
@login_required(login_url='/login/')
def disease_detection(request):
    recommendation = None

    if request.method == 'POST':
        crop = request.POST.get('crop')
        problem = request.POST.get('problem')

        if problem == 'Yellow Leaves':
            recommendation = 'Possible nutrient deficiency or watering issue. Check soil moisture and soil nutrients.'

        elif problem == 'Brown Spots':
            recommendation = 'Possible fungal leaf disease. Inspect affected leaves and seek local agricultural advice.'

        elif problem == 'Holes in Leaves':
            recommendation = 'Possible insect damage. Inspect leaves for pests.'

        elif problem == 'Wilting':
            recommendation = 'Possible water stress or root problem. Check soil moisture and drainage.'

        return render(request, 'disease.html', {
            'recommendation': recommendation,
            'crop': crop,
            'problem': problem
        })

    return render(request, 'disease.html')

def register(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            error = "Passwords do not match."
        elif User.objects.filter(username=username).exists():
            error = "Username already exists."
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            return redirect('login')

    return render(request, 'register.html', {'error': error})


def user_login(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('dashboard')
        else:
            error = "Invalid username or password."

    return render(request, 'login.html', {'error': error})
def user_logout(request):
    logout(request)
    return redirect('login')
