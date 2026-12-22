# import numpy as np
# marks = np.array([75,80,90,65,85])
# print(marks)


#reate a null vector of size 10 but the fifth value which is 1.
# import numpy as np

# arr = np.zeros([10])
# arr[5] = 1
# print(arr)

# Ask user to input two numbers a, b. Write a program to generate a random array of shape (a, b) and print the array and avg of the array.
# import random
# import numpy as np

# a = int(input("enter number of rows: "))
# b = int(input("enter number of columns: "))

# arr = np.random.randint(1,100,size=(a,b)) 
# print("random array: ")
# print(arr)
# print("average:", np.mean(arr))

#Write a function to create a 2d array with 1 on the border and 0 inside. Take 2-D array shape as (a,b) as parameter to function.
# Eg.-

# [[1,1,1,1],
# [1,0,0,1],
# [1,0,0,1],
# [1,1,1,1]]

import numpy as np

def create_array(a,b):
    arr = np.ones((a,b),dtype=int)
    arr[1:2,1:2]=0
    return arr
result = create_array(4,4)
print(result)




