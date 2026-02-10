N=int(input("enter no of students"))
marks=[0]*N

regno=617

for i in range(N):
    marks[i]=int(input("enter marks"))
print("before adding or deducting complimentary marks ")

print(marks)

temp=[0]*N
for i in range(N):
    temp[i]=marks[i]
    if(regno%2==0):
        temp[i]=temp[i]-2
    else:
        temp[i]=temp[i]+2
print(temp)
validf=0
valid=0
print("after adding or deducting complimentary marks by checking with regno")
for i in range(N):
    if(0<= temp[i]<=100):
        valid=valid+1
    if (90 <= temp[i] <= 100):
        print(temp[i], "Excellent")
    elif (75 <= temp[i] <= 89):
        print(temp[i], "Very Good")
    elif (60 <= temp[i] <= 74):
        print(temp[i], "Good")
    elif (40 <= temp[i] <= 59):
        print(temp[i], "Average")
    elif (0 <= temp[i] <= 39):
        print(temp[i], "Fail")
        validf = validf + 1
    else:
        print(temp[i], "Invalid")

print("Total Valid Students:", valid)
print("Total Failed Students:", validf)