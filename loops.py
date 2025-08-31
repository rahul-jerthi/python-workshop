# loops --
# for loops ---> apn ko rukna kb hai
# while loops ---> kb tk ruka hai
# loops use krte hai jb hme kisi cheez ko baar baar krna hota hai

# for i in range(11): #11-1
#     print(i)
  
# for count in range(0,11,5):
#     print(count) 

# user se input lenge
# uski table print krnege

# num = int(input("Enter a number: "))
# for m in range(1,11):
#     mul = num * m
#     print(mul)

# num = int(input("Enter a number: "))
# for m in range(1,11):
#     print(num * m)

# num = int(input("Enter a number: "))
# for i in range(num,(num*10)+1,num):
#     print(i)

    
# 1 , 20  count krna hai agr bich 10 hai to ruk jana    
# for i in range(1,21):
#     if i == 10:
#         print("ok done")
#         continue
#     print(i)


# while loop
# num = 1
# while num <= 10:
#     print(num)
#     num = num + 1

# calu banaynge 
# values ko add krega 
# condition hai rukne ki jb 0
# toatal print 

toatl = 0
while True:
    num = int(input("Enter you number: ") )
    if num == 0:
        break
    toatl = toatl + num
    
print("total sum is:",toatl)    