def f(i,values=[]):
    values.append(i)
    print(values)

f(1)
f(2)
f(3)

#here we have f(i,values[]) so it runs from left to right while vaues is empty default lst in which we append values where when we call 1 it 
#gets included in it then again goes to f(2)where it calls and adds 2to [1] i.e [1,2] just like f(3) gets [1],[1,2],[1,2,3]