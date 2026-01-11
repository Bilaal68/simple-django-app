from django.shortcuts import render

def home(request):
    context = {
        'title': 'Welcome to Simple App',
        'message': 'This is a simple Django application with HTML templates.',
        'features': [
            'Django Framework',
            'HTML Templates',
            'Bootstrap Styling',
            'Responsive Design'
        ]
    }
    return render(request, 'webapp/home.html', context)

def about(request):
    context = {
        'title': 'About Us',
        'message': 'Learn more about our simple application.',
        'team': [
            {'name': 'Developer', 'role': 'Full Stack Developer'},
            {'name': 'Designer', 'role': 'UI/UX Designer'},
        ]
    }
    return render(request, 'webapp/about.html', context)
