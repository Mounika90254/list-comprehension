#List comprehension:Every list comprehension can be re-written as for loop,But every for-loop can't be re-written in list comprehension.
#Syntax:a=[expr for var in collection/range]
'''a=["codegnan","python","course"]
b=[i.upper() for i in a]
print(b)'''


'''a=["vja","hyd","vzg"]
b=[i.title() for i in a]
print(b)'''

'''a=[2,4,6,7,8,12,13]
#[1,4,36,49,64,144,169]
b=[i*i for i in a]
print(b)'''

'''a=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
a=[i for i in range (16)]
print(a)'''


#even:
'''a=[i for i in range (16) if i%2==0]
print(a)'''

#String:
'''fruits=["apple","grapes","mango","kiwi","dragon","berry"]
a=[i for i in fruits if "a" in i]
print(a)'''

'''fruits=["apple","grapes","mango","kiwi","dragon","berry"]
a=[i for i in fruits if "a" not in i]
print(a)'''


'''a=[i**2 if i%2==0 else i*5  for i in range (21)]
print(a)'''


'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i]+b[i] for i in range(5)]
print(c)'''


#method-2:

'''c=[a[i]+b[i] for i in range(len(a))]
print(c)'''







    
