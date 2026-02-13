import array as arr
#Create an array
array_num = arr.array('i',[1,3,5,3,7,9,3])
print("Original array:", array_num)
# Count number of occurenes
print("The number of occurences of the number 3 in the said array" + str(array_num.count(3)))
# Reverse the array
array_num.reverse()
print("Reverse the order of the items:")
print(array_num)