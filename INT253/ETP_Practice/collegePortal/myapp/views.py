from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse, Http404

# def home(request):
#     return HttpResponse("""
#         <h1>Home Page</h1>
#         <p>Yeh hamara main page hai.</p>
#         <a href="about/">About Page par jao</a>
#         <br>
#         <a href="/contact/">Contact Page par jao</a>
#         <br>
#         <a href="/profile/Shivang/25">Student Profile</a>
#         <br>
#         <a href="/search/">Student Data Search</a>
#     """)

# def about(request):
#     return HttpResponse("""
#         <h1>About Page</h1>
#         <p>Tum Home se click karke yahan aa gaye!</p>
#         <a href="/">Wapas Home par jao</a>
#         <a href="/contact/">Contact Page par jao</a>
#     """)

# def contact(request):
#     return HttpResponse("This Contact Page" """<br> <a href="/">Back to Home</a> <br> <a href="/about/">Back to About</a>""")



# def profile(request,name,roll):
#     return HttpResponse(f"The name of the Student is: {name} with Roll No:{roll} <br> <a href='/'>Back</a>")

# STUDENTS={
#     101:"Aarav",
#     102:"Priya",
#     103:"Rohan",
# }


# def search(request):
#     name = request.GET.get("name")

#     if not name:
#         raise Http404("No Data Found");
#     return HttpResponse(f"Tumne Search kiya: {name} <br> <a href='/'>Back</a>")


# def roll_Search(request, roll):
#     student_name = STUDENTS.get(roll)
#     if student_name is None:
#         raise Http404("No Data Found")
#     return HttpResponse(f"The roll No. is: {roll} | Name: {student_name} <br> <a href='/'>Back</a>")


# STUDENTS={
#     "Aarav",
#     "Priya",
#     "Rohan"
# }
# def listall(request):
#     return render(request,'student.html',{'STUDENTS':STUDENTS})



from .forms import RegistrationForm
from django.shortcuts import redirect
from .models import Student
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate
from .forms import LoginForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout


def home(request):
    return render(request,'Home.html')

def Login(request):
    form=LoginForm()
    if request.method=="POST":
        form=LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password=form.cleaned_data['password']
            user = authenticate(
                request,
                username=username,
                password=password
            )
            if user is not None:
                login(request,user)
                return redirect('profile')
            else:
                Error="Invalid Username or Password"
                return render(request,'login.html',{"form":form, "Error":Error})
        else:
            Error="Form Not Valid"
            return render(request,'login.html',{"form":form, "Error":Error})
    return render(request,'login.html',{"form":form})



def profile(request):
    if request.user.is_authenticated:
        username = request.user.username
        email=request.user.email
        return render(request,'profile.html',{"name":username, "email":email})
    else:
        return redirect('login')

def Logout(request):
    if request.method=="POST":
        logout(request)
        return redirect('login')



def Register(request):
    form = RegistrationForm()
    if request.method=="POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            if form.cleaned_data['password']==form.cleaned_data['confirm_password']:
                if not User.objects.filter(username=form.cleaned_data['username']).exists():
                    user = User.objects.create_user(
                        username=form.cleaned_data['username'],
                        email=form.cleaned_data['email'],
                        password=form.cleaned_data['password']
                    )
                    Student.objects.create(
                        user=user,
                        name = form.cleaned_data['name'],
                        email = form.cleaned_data['email'],
                        age = form.cleaned_data['age'],
                        phone = form.cleaned_data['phone']
                    )
                    return redirect('success')
                else:
                    Error="Username already Exists!!"
                    return render(request,'register.html',{"Error":Error, "form":form})
            else:
                Error = "Password fields mismatched!"
                return render(request,'register.html',{"Error":Error, "form":form})
        else:
            Error = "Form Validity Failed!!"
            return render(request,'register.html',{"Error":Error, "form":form})

    return render(request,'register.html',{"form":form})


    # if request.method=='POST':
    #     name = request.POST.get('name','').strip()
    #     email = request.POST.get('email','').strip()
    #     if not name or not email:
    #         error = "Both fields are Compulsory to fill"
    #         return render(request,'register.html',{"error":error},status=400)
    #     else:
    #         return HttpResponse(f"Welcome {name}! Your Email is registered as : {email}")
    # return render(request,'register.html')


def success(request):
    return HttpResponse("Registration Successfull!!")


def details(request):
    data = Student.objects.all()
    return render(request,'details.html',{"data":data})


def search(request):
    if request.method=="POST":
        id = request.POST.get("id").strip()
        if not id:
            return HttpResponse("Input Invalid")
        elif id.isdigit():
            id = int(id)
            try:
                data = Student.objects.get(id=id)
                return render(request,'search.html',{"data":data})
            except:
                data=None
                Error="Id Does Not Exist"
                return render(request,'search.html',{"Error":Error})

    return render(request,'search.html')









# def student_profile(request):
    # data = {
    #     'name' : 'Aman',
    #     'roll' : '245',
    #     'department' : 'CSE',
    #     'year' : 4
    # }


    # data = {
    #     'name': 'Aman',
    #     'marks': 90,
    #     'subjects': ['Java', 'Python', 'Django']
    # }
    # return render(request,'student.html',data)


def student_result(request,roll):
    data = {
        'name': 'Aman',
        'marks': 72
    }

    listData = {
        101: "Aman",
        102: "Simran",
        103: "Rohan"
    }

    if roll in listData:
        name = listData[roll]
        return HttpResponse(f"{name}")
    else:
        raise Http404("Student Not Found")

    # return render(request, 'student.html', data)



# def formCreation(request):
#     form = RegistrationForm()
#     if request.method=="POST":
#         form = RegistrationForm(request.POST)
#         if form.is_valid():
#             name = form.cleaned_data['name']
#             email = form.cleaned_data['email']
#             age = form.cleaned_data['age']
#             phone = form.cleaned_data['phone']
#             print(name,email,age,phone)
#             # return HttpResponse(f"POST Working Perfectly, Details are: {name},{email},{age},{phone}")
#             return redirect('success')
#     return render(request,'form.html',{"form":form})




