#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************
#      ***************************     function calls nikal diye hai if you want to run functiion first call the functionbs   *************





# Decorator ko har function call par kaam karne ke liye ek inner wrapper function chahiye hota hai.


# def logger(func):
#     def wrapper():
#         print("Function start ho raha hai...") 
#         func()
#     return wrapper     #return wrapper isliye karte hain kyunki hum original function ki jagah ek naya modified function (wrapper) dena chahte hain



# @logger
# def say_hello():
#     print("hello0")

# say_hello()



# ---*****-----****----

# 🧅 Wapas Onion Layers Mein Dekho:
# Layer 1 (repeat(n)): Yeh sirf n lega. Aur decorator return karega.

# Layer 2 (decorator(func)): Yeh original function lega. Aur wrapper return karega.

# Layer 3 (wrapper()): Yeh actual loop chalayega.

# def repeat(n):
#     def decorator(func):
#         def wrapper():
#             for i in range (n) :
#                 func()
#         return wrapper   
#     return decorator

# # ---*****-----****----

# @repeat(5)
# def say_hello():
#     print("helloo")
 


# # ===========================================



# # new 


# def double(func):
#     def wrapper():
#         result = func()
#         return result * 2

#     return wrapper

# @double
# def get_number():
#     return 5


# # testing diffrent versions for understanding 

# import time

# def double(func):
#     result = func() # ❌ Bahar call kiya
#     print(f"[Bahar] Result mil gaya: {result}")

#     def wrapper():
#         return result * 2
#     return wrapper

# @double
# def get_number():
#     print("➡️ Function chal raha hai...")
#     time.sleep(5)
#     return time.time() # Abhi ka time return karega




# # output 
# # ➡️ Function chal raha hai...
# # [Bahar] Result mil gaya: 1796978646.9052374
# # 3593957293.810475
# # 3593957293.810475
# # ******************************************|

# # 2
# import time

# def double(func):
#     def wrapper():
#         result = func() # ✅ Andar call kiya
#         print(f"[Andar] Result mil gaya: {result}")
#         return result * 2
#     return wrapper

# @double
# def get_number():
#     print("➡️ Function chal raha hai...")
#     return time.time() # Abhi ka time return karega



# output  
# ➡️ Function chal raha hai...
# [Andar] Result mil gaya: 1796978761.836726
# 3593957523.673452
# ➡️ Function chal raha hai...
# [Andar] Result mil gaya: 1796978761.8368201
# 3593957523.6736403


# *********************************************************************************/




# practise decorate 

# def uppercase(func):
#     def wrapper():
#         result = func()

#         return result.upper()

#     return wrapper

# @uppercase
# def greet():
#     return "hello"


# *****************************
# galti se maine 3 layer bana de this uska explanation : 
# Aapne check_login ke andar phir se decorator() bana diya.
# Yaad karo, jab check_login koi argument accept nahi kar raha (jaise @check_login bina brackets ke), toh use sirf 2 layers chahiye:

def check_login(func):
        def wrapper(*args):
            if args[0] == True :
                return func(*args)

            else:
                return ("Please login")
        return wrapper



# @check_login
# def get_dashboard(is_logged_in):
#     return "Welcome to Dashboard"

# print(get_dashboard(False)) 
# # Output: Please login

# print(get_dashboard(True))  
# # Output: Welcome to Dashboard



# **********************************************************************
routes = {}
def register(path):
     def decorator(func):
        def wrapper(*args) :
                routes[path] = func
                return func(*args)       #he kadhi active hijar jevha in real request yenar 
        return wrapper
     return decorator
        