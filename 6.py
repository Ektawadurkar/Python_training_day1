arr=[[1,2,3,4],
     [4,5,6,7],
     [8,9,10,11],
     [12,13,14,15]]
for i in range(0,4):
    print(arr[i].pop())

#here we have multidimensional array so and pop works on last element deletion here when arr[i] is 0 we delete element from 0-[1,2,3,4] i.e 4
#similarly for arr[1],arr[2],arr[3] as loop is until 3 so it will delete 4,7,11,15