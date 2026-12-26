#Q9.Given two lists of equal length, use map() to create a new list containing the product of correspondingelements.
list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
sum=lambda x,y:x*y
new_list=list(map(sum,list1,list2))
print(f"list:{list1,list2}")
print(f"sum of list 1 and list 2:{new_list}")