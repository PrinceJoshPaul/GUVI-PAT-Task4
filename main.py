"""Task - 4"""
"""Question - 1"""
PYTHON_LIST = [10,501,22,37,100,999,87,351]
EVEN_LIST,ODD_LIST = [],[]
for i in range(len(PYTHON_LIST)):
    if PYTHON_LIST[i] % 2 == 0:
        EVEN_LIST.append(PYTHON_LIST[i])
    else:
        ODD_LIST.append(PYTHON_LIST[i])

print(f"The Even numbers are: {EVEN_LIST} \nThe Odd numbers are: {ODD_LIST}")

"""Question - 2"""
"""Since the inputs are known leaving out the checks for 0 and 1"""
PRIME_LIST=[]

for i in range(len(PYTHON_LIST)):
    if PYTHON_LIST[i] % 2 == 0:
        continue
    else :
        is_prime = True
        for j in range(2,PYTHON_LIST[i]):
            if PYTHON_LIST[i] % j == 0:
                is_prime = False
                break
        if is_prime:
            PRIME_LIST.append(PYTHON_LIST[i])

print(f"The Prime numbers are: {PRIME_LIST}")

"""Question - 3"""
def is_happy(n):
    res,rem=0,0
    while n>0:
        rem=n%10
        res+=rem**2
        n=n//10
    return res
HAPPY_NUMS = []
for num in PYTHON_LIST:
    result=num
    while result != 1 and result != 4:
        result = is_happy(result)

    if result == 1:
        HAPPY_NUMS.append(num)

print(f"The Happy numbers are: {HAPPY_NUMS}")

"""Question - 4"""

a = abs(int(input("Enter a non single digit number whose first and last digit you need added: ")))
last_digit = a%10
first_digit = a
while first_digit >=10:
    first_digit//=10
print(f"The Sum of First and last digit of the number you entered is : {first_digit+last_digit}")

"""Question - 5"""

COINS = [1, 2, 5, 10]
target = 10
count = 0
for a in range(target // 1 + 1):
    for b in range(target // 2 + 1):
        for c in range(target // 5 + 1):
            for d in range(target // 10 + 1):
                if a*1 + b*2 + c*5 + d*10 == target:
                    count += 1

print (f"The number of ways to make Rs. 10 using Rs 1,2,5,10 is : {count}")

"""Question - 6"""
Q6_LIST1 = [1,2,3,4,5,6,10]
Q6_LIST2 = [5,6,7,8,9]
Q6_LIST3 = [2,3,9,10,11,12,13]

DUPLICATES = []

for i in Q6_LIST1:
    if i in Q6_LIST2 or i in Q6_LIST3:
        DUPLICATES.append(i)
for j in Q6_LIST2:
    if j not in DUPLICATES and j in Q6_LIST3:
        DUPLICATES.append(j)
DUPLICATES.sort()

print(f"The Duplicate numbers in the 3 lists are : {DUPLICATES}")



"""Question - 7"""
Q7_LIST = [1,2,3,3,4,4,5,5,6,7,8,9,10,10,11,11,11,12]
count = 0
UNIQUE_LIST = []
for i in range (len(Q7_LIST)):
    count = 0
    for j in range(len(Q7_LIST)):
        if Q7_LIST[i] == Q7_LIST[j]:
            count += 1

    if count == 1:
        UNIQUE_LIST.append(Q7_LIST[i])

print(f"The Non repeating elements of the list {Q7_LIST} are : {UNIQUE_LIST}")

"""Quetion - 8"""
#Assuming that rated list means each element in a list has a score on it by each element being a tuple inside the list.

RATED_LIST = [("Apple",10),("Mi",8),("Samsung",9),("OnePlus",7),("Freedom 251", -999)]
NORMAL_LIST = [9,2,7,6,3,4,5,1,8]

NORMAL_LIST.sort()
RATED_LIST.sort(key= lambda x:x[1])
print(f"The Minimum element on a list after it is sorted is : {NORMAL_LIST[0]}")
print(f"The Minimum element on a rated list is : {RATED_LIST[0][0]}")

"""Question - 9"""

Q9_LIST = [10, 20, 30, 9]
target=59
list_len = len(Q9_LIST)
triplet = ()
triplets = []

for i in range(list_len):
    for j in range (i+1,list_len):
        for k in range (j+1,list_len):
            if Q9_LIST[i] + Q9_LIST[j] + Q9_LIST[k] == target:
                triplet = [Q9_LIST[i], Q9_LIST[j], Q9_LIST[k]]
                if triplet not in triplets:
                    triplets.append(triplet)

print(f"The Triplets from the given list : {Q9_LIST} that add upto 59 are : {triplets}")

"""Question - 10"""

Q10_LIST = [4,2,-3,1,6]
SUB_LIST = []
list_len = len(Q10_LIST)

for i in range(list_len):
    for j in range(i+1,list_len+1):
        if sum(Q10_LIST[i:j]) == 0:
            SUB_LIST.append(Q10_LIST[i:j])

print (f"The Sublists whose sum is 0 are : {SUB_LIST}")





