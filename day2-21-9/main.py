print ("lets start day2")

name = "prathmesh"
print ("name in script is name")

print ("name in script is " + name)
print ("name in script is", name)
#seperater
print ("name in script is",name,sep="|")
print ("name in script is",name,sep="?")
print ("name in script is",name,sep="\n")

#integer
print ("2 + 2")
print (2 + 2)

location = "Mumbai"
print (location)

# fstring
print(f"name in script is {name} !")
print(f"name in script is{name}!")

#task1
"""
take inputfrom the user as name
print message like below
hello prathmesh ! welcome to python class
"""
user_name = input("what is your name? ")
print(f"Hello {user_name} ! Welcome to python class")


#upper case and lower case
print(user_name.upper())
print(user_name.lower())

serverdetails="server1|server2|server3|server4"
print("type of serverdetails is",type(serverdetails))
servers = serverdetails.split(sep="|")
print(servers)
print ("type of servers is",type(servers))

#print first server from servers list
print(servers[0])
print(servers[-1])

## variables naming rules
"""
start with letter or underscore
name or Name
## pascal Case
FirstName
##camel Case
firstName1
##snake case
first_name
"""

## data types
"""
string = "this is string" # '<str'>
integer = 10    # whole number
float = 10.5    # decimal number
boolean = True  # True or False
"""
name = "prathmesh"
pincode = 400064
hight = 5.9
is_mumbaikar = True
print(f"data type of name is {type(name)} and value is {name}")
print(f"data type of pincode is {type(pincode)} and value is {pincode}")
print(f"data type of hight is {type(hight)} and value is {hight}")
print(f"data type of is_mumbaikar is {type(is_mumbaikar)} and value is {is_mumbaikar}")

# type conversion
str_pincode = "400064"
int_pincode = int(str_pincode)
print(f"data type of int_pincode is {type(int_pincode)} and value is {int_pincode}")

str_is_pureair = "True"
bool_is_pureair = bool(str_is_pureair)
print(f"data type of bool_is_pureair is {type(bool_is_pureair)} and value is {bool_is_pureair}")


"""
better way and faster way
print(f"str_is_pureair got converted to {type(bool_is_pureair)} and value is {bool_is_pureair}")
"""
print("str_is_pureair got converted to ",type(bool_is_pureair)," and value is ",bool_is_pureair)

#old way of formatting string
print("str_is_pureair got converted to{} and value is{}".format(type(bool_is_pureair),bool_is_pureair))


name = "web01"
cpu = 70.34
disk = 82

print ("server {} -cpu {} -disk {}".format(name,cpu,disk))

size =123456789
cpu = 72.456789
disk = 82
name = "web01"

print(f"size of disk is {size:}")  # thousand separator
print(f"cpu usage is {cpu:.2f}")   # two decimal places
print(f"cpu usage is {cpu:.4f}")   # four decimal places
print(f"(3:02d):{803d}")  # padding with 0
