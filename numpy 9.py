import numpy as np 

# create a reusable file that contain functions of everything you have learnt or known in numpy 

arr = np.array([1,2,3,4,5])

#function for normalization 
def normalization (value):
	ans= (value - np.min(value))/(np.max(value)-np.min(value))
	return ans

#function for standardization 

def standardization (value):
	ans = (value - np.mean(value))/np.std(value )
	return ans 
	
# function for dot product 
def dot(array, arrT ):
	return np.dot(array,arrT)


#reminder ,and whole number 

def modf(array):
	rem, whole = np.modf(array )
	return rem, whole

#random generator 

def random (array):
	rnd = np.random.default_rng(seed=array)
	numb= rnd.standard_normal()
	return numb
	
