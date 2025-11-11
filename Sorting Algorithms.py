import random
import time
import os

# Set CLI mode
print("1) Linux")
print("2) Windows")
print("3) IDLE")
cli=int(input("Enter your interface: "))

def clear():
    if cli==1:
        os.system("clear")
    if cli==2:
        os.system("cls")

print()
clear()

# Create an empty list and ask for array length
array=[]
length=int(input("Enter array length: "))
print()
clear()

# Ask the user to select an array
print("1) Random")
print("2) Sorted")
print("3) Reverse")
print("4) Partly Sorted")
print("5) Shuffled Linear")
print("6) Linear")
print("7) Reverse Linear")
print("8) Partly Shuffled Linear")
preset=int(input("Enter an array type: "))
print()
clear()

print("Generating array...")
if preset<=4:
    for x in range(0,length):
        array.append(random.randint(0,length))
else:
    for x in range(0,length):
        valid=False
        while valid==False:
            num=random.randint(0,length)
            if num not in array:
                valid=True
                array.append(num)

if preset!=1 and preset!=5:
    print("Sorting array...")
    array=sorted(array)
if preset==3 or preset==7:
    print("Reversing array... ")
    array.reverse()
if preset==4 or preset==8:
    print("Shuffling array...")
    pos1=0
    pos2=0
    for x in range(0,length//2):
        pos1=random.randint(0,length-1)
        while pos1==pos2:
            pos2=random.randint(0,length-1)
        tmp=array[pos1]
        array[pos1]=array[pos2]
        array[pos2]=tmp
print()
clear()

# Ask the user to select a sort
print("1) Bubble Sort")
print("2) Cocktail Shaker Sort")
print("3) Bogo Sort (TEDIOUS)")
print("4) Exchange Bogo Sort (SLOW)")
print("5) Bubble Bogo Sort (SLOW)")
sort=int(input("Select an algorithm: "))
print()

def BubbleSort():
    passes=0
    swaps=0
    for x in range(0,(length-1)):
        # Start at the beginning of the list
        pos=0
        for x in range(0,length-1):
            # Swap the selected number with the number after it if it is greater
            if array[pos]>array[pos+1]:
                tmp=array[pos]
                array[pos]=array[pos+1]
                array[pos+1]=tmp
                # Display the array for each change made
                clear()
                print(array)
                swaps=swaps+1
            passes=passes+1
            pos=pos+1
    print("The array was sorted in",passes,"passes and",swaps,"swaps.")

def CocktailSort():
    passes=0
    swaps=0
    for x in range(0,(length-1)//2):
        # Start at the beginning of the list
        pos=0
        for x in range(0,length-1):
            # Swap the selected number with the number after it if it is greater
            if array[pos]>array[pos+1]:
                tmp=array[pos]
                array[pos]=array[pos+1]
                array[pos+1]=tmp
                clear()
                print(array)
                swaps=swaps+1
            passes=passes+1
            pos=pos+1
        # Instead of looping to the start of the list, work backwards to the start
        for x in range(0,length-1):
            pos=pos-1
            # Swap the selected number with the number before it if it is smaller
            if array[pos]>array[pos+1]:
                tmp=array[pos]
                array[pos]=array[pos+1]
                array[pos+1]=tmp
                clear()
                print(array)
                swaps=swaps+1
            passes=passes+1
    print("The array was sorted in",passes,"passes and",swaps,"swaps.")

def BogoSort():
    passes=0
    swaps=0
    pos1=0
    pos2=0
    # As the algorithm is random, it cannot have a set number of runs
    while array!=sorted(array):
        # Choose two random items in the list
        pos1=random.randint(0,length-1)
        while pos1==pos2:
            pos2=random.randint(0,length-1)
        # Swap the two items no matter which is greater
        tmp=array[pos1]
        array[pos1]=array[pos2]
        array[pos2]=tmp
        clear()
        print(array)
        swaps=swaps+1
        passes=passes+1
    print("The array was sorted in",passes,"passes and",swaps,"swaps.")

def ExchangeBogo():
    passes=0
    swaps=0
    pos1=0
    pos2=0
    # As the algorithm is random, it cannot have a set number of runs
    while array!=sorted(array):
        pos1=random.randint(0,length-1)
        while pos1==pos2:
            pos2=random.randint(0,length-1)
        # If the later number is smaller than the earlier one, swap them
        if array[pos1]>array[pos2] and pos1<pos2:
            tmp=array[pos1]
            array[pos1]=array[pos2]
            array[pos2]=tmp
            clear()
            print(array)
            swaps=swaps+1
        passes=passes+1
    print("The array was sorted in",passes,"passes and",swaps,"swaps.")

def BubbleBogo():
    passes=0
    swaps=0
    pos1=0
    pos2=0
    # As the algorithm is random, it cannot have a set number of runs
    while array!=sorted(array):
        pos1=random.randint(0,length-2)
        pos2=pos1+1
        # If the later number is smaller than the earlier one, swap them
        if array[pos1]>array[pos2] and pos1<pos2:
            tmp=array[pos1]
            array[pos1]=array[pos2]
            array[pos2]=tmp
            clear()
            print(array)
            swaps=swaps+1
        passes=passes+1
    print("The array was sorted in",passes,"passes and",swaps,"swaps.")



if sort==1:
    BubbleSort()
if sort==2:
    CocktailSort()
if sort==3:
    BogoSort()
if sort==4:
    ExchangeBogo()
if sort==5:
    BubbleBogo()

# Delay the closing of the program to account for Windows CLI
if cli==2:
    print("The program will close in 10 seconds...")
    time.sleep(10)
