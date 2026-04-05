#------------------------------------------ String Handling ------------------------------------------------------------------------------------

# print("prashantjha88".isalnum())    
# print("prashantjha9".isalpha())
# print("prashantjha".isalpha())
# print('888f'.isdigit())
# print('sdssseds'.islower())
# print('sdsssedsG'.islower())
# print('NUTAN'.isupper())
# print('NUTANg'.isupper())
# print('My name is Nutan'.istitle())
# print(''.istitle())
# print(' '.isspace())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# print("Nutan".find("a"))  #3
# print("Nutan".find("g"))   #-1
# print("Nutan".index("a"))   #3
# print("Nutan Gaonkar".count("a"))   #3


#check if a key exist in a dictionary
# dict = {"id": 2, "name": "ABC", "branch":"mechanical"}
# n = input("enter key here..")

# if n in dict:
#     print("key present")
# else:
#     print("not present")    




# list = [1,2,5,4,2,5,3]
# dict = {}
# for i in list:
#     dict[i] = list.count(i)
# print(dict)



#-------------------------------------------------------- Exception handling ----------------------------------------------------------------------

# n1 = int(input("enter first value: "))
# n2 = int(input("enter 2nd value: "))
# try:
#     print(n1/n2)
# except:
#     print("cant divide by zero")    

# print("To be continue")


#O/P
# enter first value: 10
# enter 2nd value: 0
# cant divide by zero
# To be continue

#O/P-
# enter first value: 4
# enter 2nd value: $          #valueError

#----------------------------------------------------------------------------------------------------------------------------

#Handling multiple error using classes

# try:
#     n1 = int(input("enter first value: "))
#     n2 = int(input("enter 2nd value: "))
#     print(n1/n2)
# except ZeroDivisionError:
#     print("cant divide by zero")    
# except ValueError:
#     print("Enter only integer value")
# print("To be continue")

#----------------------------------------------------------------------------------------------------------------------------


#Handling multiple different kinds of exception in single exception 
# try:
#     n1 = int(input("enter first value: "))
#     n2 = int(input("enter 2nd value: "))
#     print(n1/n2)
# except (ValueError, ZeroDivisionError) as message:
#     print(message)
    
#----------------------------------------------------------------------------------------------------------------------------


#The concept of default except block

# try:
#     n1 = int(input("enter first value: "))
#     n2 = int(input("enter 2nd value: "))
#     print(n1/n2)
# except (ValueError, ZeroDivisionError) as message:
#     print("Enter correct number",message)
# except:
#     print("This is default part of except block")    



#----------------------------------------------------------------------------------------------------------------------------

# if there is no error inputs are correct then try and else block will execute.
# try:  
#     a=int(input("enter first integer no: "))  
#     b=int(input("enter second integer no: "))  
#     print(a/b)  
# except (ValueError, ZeroDivisionError) as message:  
#     print("Enter correct number: ",message)  
# else:  
#     print("Everything is ok")  


#O/p -
# enter first integer no: 5
# enter second integer no: 2
# 2.5
# Everything is ok


#----------------------------------------------------------------------------------------------------------------------------


#WAP for Try, Except and finally block. The finally block runs no matter, whether an exception occurs or not.It's useful for cleanup operations like closing files or releasing resources.

# try:
#     n1 = int(input("enter first value: "))
#     n2 = int(input("enter 2nd value: "))
#     print(n1/n2)
# except (ValueError, ZeroDivisionError) as message:
#     print(message)
# finally:
#     print("I will always executed")    

#O/P:
# enter first value: 5
# enter 2nd value: 2
# 2.5
# I will always executed


#O/P:
# enter first value: 5
# enter 2nd value: 0
# division by zero
# I will always executed


#----------------------------------------------------------------------------------------------------------------------------


#Nested try except block

# try:
#     n1 = int(input("enter first value: "))
#     n2 = int(input("enter 2nd value: "))
#     try:
#         print(n1/n2)
#     except ZeroDivisionError as msg:
#         print(msg)    
# except ValueError as msg:
#     print(msg)

#----------------------------------------------------------------------------------------------------------------------------


# try:  
#     a=int(input("enter first integer no: "))  
#     b=int(input("enter second integer no: "))  
#     print(a/b)  
# except (ZeroDivisionError, ValueError) as message:  
#     print(message)  
# else:  
#     print("there are no error in try block")  
# finally:  
#     print("I am finally block I always executed whether error raise or not") 



#-----------------------------OUTPUT-1---------------------------
# enter first integer no 2
# enter second integer no 0
# division by zero 
# I am finally block i always executed whether error raise or not
#----------------------------OUTPUT-2---------------------------
# enter first integer no 2
# enter second integer no 2
# 1.0
# there are no error in try block
# I am finally block i always executed whether error raise or not    



"""
num = input("Enter number: ")
freq = {}

for i in num:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

count = 0
for value in freq.values():
    if value > 1:
        count += 1


if count == 0:
    print(-1)
else:
    print(count)
    
"""


#find 2nd largest element in list
# list = [2, 5, 6, 1, 8, 4]
# list.sort()
# print(list)
# print(list[-2])

# o/p - 6



#While loop
# i = 1
# while i < 5:
#     print(i)
#     i += 1
 

# username = ""
# password = ""
# while username != "admin" or password != "admin":
#username = input("enter username: ")
#password = input("enter password: ")



# name = "programming"
# vowels = ["a","e","i","o","u"]
# cons=0
# vowel = 0
# for i in name:
#     if i in vowels:
#         vowel +=1
#     else:
#         cons+=1
# print("consonants",cons)
# print("vowels",vowel)



#remove all occurances of a element in a list

# list = [2, 5, 3, 5, 7, 1]
# n = int(input("enter number: "))
# while n in list:
#     list.remove(n)   
# print(list)  




#calculate product of list element

# a = [2, 3, 4, 5]
# product = 1
# for i in range(len(a)):
#     product = product * a[i]
# print(product)    



#-----------------------------------------------------------------------------------------------------------------------------------------#
# --------------------------------------------------------File Handling ------------------------------------------------------------------#

# f = open("myfile.txt", 'w')
# print("Name of thf file: ", f.name)
# print("file mode: ", f.mode)
# print("readable: ", f.readable())
# print("writable: ", f.writable())
# print("file closed: ",f.closed)
# f.close()
# print("file closed: ",f.closed)


# f = open("myfile.txt", "w")
# f.write("\n Pune is a smart City\n")
# f.close()
# print("file operation is done")



# #inserting list
# f = open("myfile.txt", "a")
# mylist = ["nutan", "neha", "viraj"]
# f.writelines(mylist)
# f.close()
# print("written work has done successfully")


# f = open("myfile.txt", "r")
# print(f.read())
# f.close()



# with open("myfile.txt", "w") as f:
#     f.write("amit\n")
#     f.write("ashish\n")
#     f.write("prashant\n")
#     print("file closed: ", f.closed)
# print("file closed: ", f.closed)    


# with open("myfile.txt", "r") as f:
#     content = f.read()
#     print(content)


# f1 = open("img.jpg", "rb")
# f2 = open("image1.jpg", "wb")
# data = f1.read()
# f2.write(data)
# print("new image is available with the name")



#operation with csv file
# import csv
# f = open("student.csv","a",newline ="")
# a = csv.writer(f)
# # a.writerow(["student_id", "roll_no", "name", "mobile_no"])

# student_id = int(input("Enter student id :"))
# roll_no = int(input("enter roll number: "))
# name = input("enter name: ")
# mobile = input("enter mobile number: ")
# a.writerow([student_id, roll_no, name, mobile])
# print("Record saved succeessfully!")



import csv
f = open("std.csv", "a", newline = "")
a = csv.writer(f)
# a.writerow(["roll_no", "name", "mobile_no", "p1", "p2", "p3", "email", "total", "percentage", "result"])

roll_no = int(input("enter roll no here: "))
name = input("enter name: ")
mobile_no = int(input("enter mobile number: "))
p1 = int(input("enter p1 marks: "))
p2 = int(input("enter p2 marks: "))
p3 = int(input("enter p3 marks: "))
email = input("enter email id here: ")

total = p1+p2+p3
percentage = total/3.0
if p1 > 40 and p2 > 40 and p3>40:
    result = "pass"
else:
    result = "fail"

a.writerow([roll_no, name, mobile_no, p1, p2, p3, email, total, percentage, result])