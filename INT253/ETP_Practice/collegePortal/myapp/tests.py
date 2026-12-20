from django.test import TestCase

# Create your tests here.

# class HomeTest(TestCase):
#     def testing_Home(self):
#         response=self.client.get('/')
#         self.assertEqual(response.status_code,200)
#         self.assertContains(response,"This is Landing Page")


# class LoginTest(TestCase):
#     def testing_Login(self):
#         response=self.client.get('/navigatelogin/')
#         self.assertEqual(response.status_code,200)
#         self.assertContains(response,"Login")

# class RegisterTest(TestCase):
#     def testing_Register(self):
#         response=self.client.get('/navigateregister/')
#         self.assertEqual(response.status_code,200)
#         self.assertContains(response,"Sign Up")

# class UnknownTest(TestCase):
#     def testing_Unknown(self):
#         response=self.client.get('/Unknown/')
#         self.assertEqual(response.status_code,404)


# class Testing(TestCase):
#     def testing_Student(self):
#         response1 = self.client.get('/student_result/101')
#         response2 = self.client.get('/student_result/102')
#         response3 = self.client.get('/student_result/103')
#         response4 = self.client.get('/student_result/999')
#         response5 = self.client.get('/student_result/abc')

#         self.assertEqual(response1.status_code,200)
#         self.assertContains(response1,"Aman")
#         self.assertEqual(response2.status_code,200)
#         self.assertContains(response2,"Simran")
#         self.assertEqual(response3.status_code,200)
#         self.assertContains(response3,"Rohan")
#         self.assertEqual(response4.status_code,404)
#         self.assertEqual(response5.status_code,404)


class GetPostTesting(TestCase):
    def testing_GetPost(self):
        response = self.client.post('/register/',{
            'name':'Shivang',
            'email':'shiva@gmail.com'
        })

        response1 = self.client.get('/register/')


        self.assertEqual(response.status_code,200)
        self.assertContains(response,"Welcome Shivang! Your Email is registered as : shiva@gmail.com")

        self.assertEqual(response1.status_code,200)
        self.assertContains(response1,"Sign Up")


class ValidityTesting(TestCase):
    def testing_Validity(self):
        response = self.client.post('/register/',{
            'name':'Shivang',
            'email':'shiva@gmail.com'
        })

        self.assertEqual(response.status_code,200)
        self.assertContains(response,"Welcome Shivang! Your Email is registered as : shiva@gmail.com")

        response1 = self.client.post('/register/',{
            'name':'Shivang',
            'email':''
        })

        self.assertEqual(response1.status_code,400)
        self.assertContains(response1,"Both fields are Compulsory to fill",status_code=400)



        response2 = self.client.post('/register/',{
            'name':'',
            'email':'shiva@gmail.com'
        })

        self.assertEqual(response2.status_code,400)
        self.assertContains(response2,"Both fields are Compulsory to fill",status_code=400)


        response3 = self.client.post('/register/',{
            'name':'',
            'email':''
        })

        self.assertEqual(response3.status_code,400)
        self.assertContains(response3,"Both fields are Compulsory to fill",status_code=400)


        response4 = self.client.post('/register/',{
            'email':'shiva@gmail.com'
        })

        self.assertEqual(response4.status_code,400)
        self.assertContains(response4,"Both fields are Compulsory to fill",status_code=400)


        response3 = self.client.post('/register/',{
            'name':'         ',
            'email':'shiva@gmail.com'
        })

        self.assertEqual(response3.status_code,400)
        self.assertContains(response3,"Both fields are Compulsory to fill",status_code=400)



