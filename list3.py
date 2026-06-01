LIST = [4, -1, 9, 5, -5, -9, 10, 6, 3, 21]
print("Original Lift : ", LIST)

sum = 0
for i in LIST:
    sum=sum+i
avg= sum/len(LIST)
print(avg)
print(sum)   
LIST.sort()
print("Smallest element is", LIST[0])
print("Largest element is", LIST[-1])
