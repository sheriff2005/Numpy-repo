import numpy as np 
#statistical summary using numpy 

sets = np.array([1,3,4,5,6,7,9,11,17])

print(np.mean(sets))
print(np.median(sets))
print(np.max(sets))
print(np.min(sets))
print(np.round(np.var(sets)))
print(np.round(np.std(sets)))

print(np.argmin(sets))
print(np.argmax(sets))
print(np.percentile(sets))