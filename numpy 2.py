import numpy as np 


# vectorized calculation or broadcasting 
# broadcasting 
# where - filtering to preserve the shape of an array 
# element-wise operations ( and , or , not )
array1 = np.array([[1,2,3,4]])
array2= np.array([[1],
   							[2],
   							[3],
   							[4]])
#1. broadcasting 

print (array1 * array2 )

# filtering 

scores = np.array([100,90,56,36])
failed = np.where(scores<75, scores , 0)
passed = np.where(scores>=75, scores, 0)

print(failed)
print(passed)

# filtering plus using the element -wise operators , you are given the ages of residents in a community find out adults , teenagers , senior citizens (65+), and toodlers 

ages = np.array ([[34,12,13,56], [99,56,45,87], [45,11,14,17], [0.5,19,21,88]])

teenagers = np.where((ages>10) &(ages<20), ages, 0)
adults = np.where(ages>19, ages, 0)
toodlers = np.where(ages<1, "toodler", "normal")
senior_citizens = np.where(ages>65, "snr_citizens", "norm")
print(teenagers )
print(adults)
print(toodlers)
print(senior_citizens)

