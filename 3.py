a=[1,2,3,4,5,6,7,8,9]
a[::2]=10,20,30,40,50,60
print(a)

#ValueError: attempt to assign sequence of size 6 to extended slice of size 5
#bcoz 1-10,3-20,5-30,7-40,9-50 and hence 60 is remaining

