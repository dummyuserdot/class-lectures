# a = [45, 12, 89, 33, 5]
# # slicing  
# # slicing  or index == []
# # [start : stop : step]
# print(a[0 : 5 : 3])

# a = {1,2,3,4,5}
# print(6 in a)

# allow duplicate 

# data = {1,2,3,4,5} # split
# a,b,*c,d = data
# print(a)


# a = set()
# email = input("Email : ")
# password = input("password : ")
# a.update([email, password])
# print(a)


# ref and copy 

# a = [1,2,3,4]
# b = a
# b.append(5)
# print(a)


a = [1,2,3,4]
b = a
b.append(5)
print(a)

a = [1,2,3,4]
b = a.copy()
b.append(5)
print(a)