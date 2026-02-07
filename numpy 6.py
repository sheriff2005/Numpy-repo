import numpy as np 
#data normalization module, standardization and normalization 

age = np.array([20,16,22,56])
weight = np.array([45,90,77,88])

age_norm =((age - np.min(age)))/(np.max(age)-np.min(age))

weight_norm = ((weight -np.min(weight)))/(np.max(weight)-np.min(weight))
print (age_norm)
print(weight_norm)

# standardization 

glucose= np.array([120,180,190,200,78,59])
glucose_stand = (glucose - np.mean(glucose))/np.std(glucose)
print(glucose_stand)