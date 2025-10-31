myList = [20, 3, 4, 11] #index position order [0, 1, 2, 3]
indexeditem = myList[2] #this variable is equal to the value in the second position of the array

person ={
    "name": "Jeffrey",
    "age": 33,
    "favoritefood": "pizza"
}

jeffreysage = person["age"]
jeffreysage = person.get("age")
jefferysfood = person["favoritefood"]

#assignment operators
x = 10
y = 5
x += y  # x = x + y    # x is now 15
x -= y  # x = x - y    # x is now 10





#lets create our first function
def myfunction(): print("Hello World")
myfunction()  #calling the function to execute the code inside the function block


#function that turns celsius to fahrenheit


def converter(c):
    f = (c*9/5)+32
    return f

print(converter(20))  #32
"""
def converter(5):
    f = (c5*9/5)+32
    return f
    """

#conditional statements why boolean logic is important
a = 2
b = 10
if a > b: print("a is greater than b")
elif b > a: print("b is greater than a")
else: print("a is equal to b")

#looping statements

#loop thur array
colors = ["red", "blue", "green", "yellow"] 
#create a for loop that prints each color in the colors array
for color in colors:
    print(color)      
#loop that runs 4 times
for i in range(4): # this will print 0,1,2,3 its starting at 0 this is a start/stop. 
    print("This is loop option number:", i) 
for i in range(2,5): # this will print 2,3,4 its starting at 2 and stopping before 5
    print("This is loop option number:", i)

def reversethis(aj):
    aj_list = list(aj)
    left = 0
    right = len(aj_list) - 1
    while left < right:
        aj_list[left], aj_list[right] = aj_list[right], aj_list[left]
        left += 1
        right -= 1
    return "".join(aj_list)

print(reversethis("heaven NEVAEH"))