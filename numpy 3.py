import numpy as np 

#Transposing arrays and swapping axes 
array = np.arange(24).reshape((4,6))
print (array)
array = array.swapaxes(0,1)
print(array)