import numpy as np 
#slicing using index "
alpha = np. array([[['a','b','c'], ['d','e','f'],['g','h','i']],
							 	[['j','k','l'],['m','n','o'],['p','q','q']],
								[['r','s','t'],['u','v','w'],['x','y','z']]])
								
#write my name using slicing 
name= alpha[2,0,1] +alpha[0,2,1]+alpha[0,1,1]+alpha[2,0,0]+alpha[0,2,2]+alpha[0,1,2]+alpha[0,1,2]

print(f"my name is {name}")

#you are give name of students in a class as an array , you are asked to find their corresponding scores using slicing and Boolean indexing for example a student named sheriff 

math = np.array([99, 67,45, 66,25])
stud = np.array(["sheriff","bob","jelly","wes","maria"])
#returns the math value of the index of stud that is named sheriff 
print(math[stud=="sheriff"])