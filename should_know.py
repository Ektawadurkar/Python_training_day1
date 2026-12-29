'''math=50
phy=50
chem=60
print(id(math))
print(id(chem))
print(id(phy))'''

#type casting
'''print(2+2)
print('2'+'2')
a=input("Enter a:")
b=input("Enter b:")
print(a+b)


a=int(input("Enter a:"))
b=int(input("Enter b:"))
print(a+b)'''


# #int()
# print(int(3.14))
# #print(int(10+5j))
# print(int(True))
# print(int(False))
# #print(int("4.22"))
# print(int("4"))
# #print(int("pranshant"))

# #float()
# print(float(3.14))
# #print(float(10+5j))
# print(float(True))
# print(float(False))
# #print(float("4.22"))
# print(float("4"))
# #print(int("pranshant"))


'''print(complex(3.14))
#print(complex(10+5j))
print(complex(True))
print(complex(False))
#print(complex("4.22"))
print(complex("4"))
#print(complex("pranshant"))
print(complex(5,-3))
print(complex(True,False))

'''
#int float complex #false
#ctrl+/
# print(bool())
# print(bool(0))
# print(bool(15))
# print(bool(3.14))
# print(bool(0.0))
# print(bool(1+2j))
# print(bool(0+0j))
# print(bool(-1))
# print(bool(False))


#1. rstrip()===> To remove spaces at right hand side
#2. lstrip()===> To remove spaces at left hand side
#3. strip()===> To remove spaces at both hand side

# prog=input("Enter your prog name:")
# p_name=prog.strip()
# if p_name=='Python':
#     print(p_name)
# elif p_name=='Java':
#     print(p_name)
# elif p_name=='Cpp':
#     print(p_name)
# else:
#     print("Wrong")




# 
# 
# 160
# 40 
# 110

# 


# for i in range(1,11):
#     print(i*2," ",i*3," ",i*4," ",i*5," ",i*6," ",i*7," ",i*8," ")

# print()


# for i in range(1,11):
#     print(i*12," ",i*13," ",i*14," ",i*15," ",i*16," ",i*17," ",i*18," ")

# print()

'''TASK write p to accapt three paper marks and calculate total mrks 
percentsge and display and check if percent iss greater than equal to 65 and gender is male so he
is eligible else not'''
n1=int(input("Marks of paer 1"))
n2=int(input("Marks of paper "))
n3=int(input("Marks of paper 3"))

total_marks=n1+n2+n3
percent=total_marks/3
print(percent)
print("percentage is:",percent)
print("Total marks",total_marks)
gender=input("Enter gender M/F:")
if percent>=65 and gender=='M':
    print("Eligible")
else:
    print("Not")

