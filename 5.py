def func(value,values):#[1,2,3] bcoz of v we passed below
    var=1
    values[0]=44 #[44,2,3] it gets changed as we passed it

t=3#t is 3 here
v=[1,2,3]
func(t,v)#we changed value and values as t ,v 
print(t,v[0])#3,44
#here we get 3 44 bcoz 
