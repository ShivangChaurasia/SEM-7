from django.urls import path
from myapp import views
from django.contrib import admin

urlpatterns = [
    path('admin/',admin.site.urls),
    # path('', views.home),
    # path('about/', views.about),
    # path('contact/',views.contact),
    # path('profile/<str:name>/<int:roll>', views.profile),
    # path('search/',views.search),
    # path('roll_Search/<int:roll>/', views.roll_Search),

    # path('listall/',views.listall),
    path('',views.home),

    # path('login/',views.navigateLogin, name='loginjayega'),
    # path('register/',views.navigateRegister, name='regjayega'),


    path('login/',views.Login,name="login"),
    path('register/',views.Register),



    # path('student_profile/',views.student_profile),
    # path('student_result/',views.student_result),
    path('student_result/<int:roll>',views.student_result),
    # path('form/',views.formCreation),
    path('success/',views.success,name='success'),
    path('details/',views.details),
    path('search/',views.search),
    path('profile/',views.profile,name="profile"),
    path('logout/',views.Logout,name="logout"),


]