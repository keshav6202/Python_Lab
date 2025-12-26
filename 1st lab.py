#!/usr/bin/env python
# coding: utf-8

# # Checking of Version

# In[5]:


get_ipython().system('Python --version')


# In[9]:


if 10 > 5 :
    print("10 is greater")
     print("Inside if block")


# In[10]:


if 10 > 5 :
    print("10 is greater")
    print("Inside if block")


# # `Comments in python`
# 1. Single line comments(#)
# 2. Multiple line comments(""" """) or (''' ''')

# In[13]:


a=input("Enter 1st number:") # for input we use input function
b=input("Enter 2nd number:") 
if a > b:
    print("Largest")
else:
    print("Smallest")
    
'''1st lab python'''


# # Variables
# 1. It is a container which stores a value
# 2. Always start with letters 
# 2. It cannot start with any digit or special symbol

# In[16]:


1a=24


# In[17]:


a= 24


# In[18]:


a


# # Data Types (Define the type of value stored)
# 1. Integer(int)
# 2. Float
# 3. String (str) ---> " " or ' '
# 4. Boolean (bool)
# 5. List ---> []
# 6. Tuple ---> ()
# 7. Set ----> {}
# 8. Dictionary (dict) ----> {} ` Key-Value pair store`

# In[21]:


a = 10
b = 2.5
c = 'Python' # can be also used for string " "
d = "Keshav"
e = True
print(type(a))
print(type(b))
print(type(d))
print(type(e))


# # TypeCasting
# 1. It is used to convert one data types to another data types.

# In[25]:


a = "10"
b = int(a)
c = float(a)
print(type(a))
print(type(b))
print(type(c))


# # User Input
# 1. To take input from user.
# 2. Always take string in python.

# In[2]:


name = input("Enter your name:")
print(name)


# In[5]:


a = input("a") # Here it will take string so output is coming 12 that means concatenating
b = input("b")
c = a + b
print(c)


# In[6]:


a = input("a") # Here it will take string so output is coming 12 that means concatenating
b = input("b")
c = a + b
print(c)


# # To convert string into integer

# In[16]:


# Sum of 2 numbers
a = int(input("a:"))
b = int(input("b:"))
c = a + b
print("Sum of a and b is:",c)


# # # eval is used for float as well as integer

# In[13]:


a = eval(input("a:"))
b = eval(input("b:"))
c = a + b
print("Sum of a and b is:",c)


# # Exp-1.( Installation , Data types , Compute distance between two points, sum of two numbers)

# ### Compute distance between two points

# In[14]:


x1 = int(input("Enter the value of x1:"))
x2 = int(input("Enter the value of x2:"))
y1 = int(input("Enter the value of y1:"))
y2 = int(input("Enter the value of y2:"))
distance = ((x2-x1)**2 + (y2-y1)**2 ) ** 0.5
print(distance)


# In[15]:


import math
x1 = int(input("Enter the value of x1:"))
x2 = int(input("Enter the value of x2:"))
y1 = int(input("Enter the value of y1:"))
y2 = int(input("Enter the value of y2:"))
distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
print(distance)


# In[ ]:




