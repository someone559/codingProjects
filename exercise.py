#translates from base 10 to base 2 whole numbers (Z)

import math
def findMin(number):
    if number==0:
        return 1
    if number>0:
        bits=1
        while number>2**(bits-1)-1:
            bits+=1
        return bits
    else:
        bits=1
        while abs(number)>2**(bits-1):
            bits+=1
        return bits
def decimalToBinary(num,size):
    newNum=[]
    big=2**(size-1)
    for i in range(size):
        if(num-big>=0):
            newNum.append(1)
            num-=big
        else:
            newNum.append(0)
        big//=2
        
    return newNum
def returnStringOfBinaryNum(num):
    number=""
    for n in num:
        number+=str(n)
    return number
def xor(num):
    xored=""
    for digit in num:
        if digit=="1":
            xored+="0"
        else:
            xored+="1"
    return xored
def add1(number):
    reverseNum=str(number)[::-1]
    if "0" in reverseNum:
        newReverseNum=""
        indexToSkip=reverseNum.index("0")
        for i in range(len(reverseNum)):
            if i>indexToSkip:
                newReverseNum+=reverseNum[i]
            elif i==indexToSkip:
                newReverseNum+="1"
            else:
                newReverseNum+="0"

        return newReverseNum[::-1]
    else:
        RN=""
        for i in range(len(str(number))):
            RN+="0"
        return RN
number=int(input("enter the number you want to see as a binary representation\n"))
min=findMin(number)
size=int(input(f"enter the amount of bits (has to be a minimum of {min})\n"))
if number>=0:
    NumberBeforeXor=returnStringOfBinaryNum(decimalToBinary(number,size))
    print(str(NumberBeforeXor))
else:
    NumberBeforeXor=returnStringOfBinaryNum(decimalToBinary(abs(number),size))
    NumberAfterXor=xor(NumberBeforeXor)
    FinalNumber=add1(NumberAfterXor)
    print(FinalNumber)