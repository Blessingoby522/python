# #String methods
# name = "anthony eleanor"
# # # print(name.title())

# # # print(name.endswith("or"))    #Endswith attribute
# # new_name = name.replace("anthony", "emeka") #mutiple attribute
# # print(new_name) 

# # print(name.split(" "))                                          #String Signs
# # first_name = name.split(" ")[0] #Sequence type              #( ) = parenthesis
# # print(first_name)                                           #[ ] = brackets
                                                                #{ } = braces
# # fname, lname = name.split(" ")
# # print(fname)
# # print(lname)


#List methods #(These are partially mutable)                    # List signs
fruits = ["apple", "banana", "orange"]                        # append()
x, y, z = fruits                                              # insert()
print(x)                                                      # pop()
print(y)                                                      # remove()
print(z)                                                      # clear()
fruits = ["apple", "banana", "cherry"]
fruits.append("grapes")
print(fruits)

fruits.insert(2, "mango")
print(fruits)

# fruits.pop()
# print(fruits)

# fruits.remove("banana")
# print(fruits)

# fruits.clear()
# print(fruits)

#slicing
# name ="Data Engineering"    # Outliers are information that are not needed
# print(name[0:5])            # Datatype [start: Stop] #Skipped 1
# print(name[0:9:2])          # Datatype[Start: Stop: Stop] #Skipped 2

# print(name[4:])               ##Skipped 4 and read to the end
# print(name[:9:3])             #Skipped3

# #example 2
# name = "DataEngineering"
# # print(name[4:9])
# # print(name[:9:3])
# # print(name[-12:-3])
# # print(name[-12:])
# print(name[-12:10])

# name = "abcdefghijklmnop"    #(Reverse slicing)
# print(name[::1])
# print(name[::-1])