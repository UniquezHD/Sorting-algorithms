import random
import math
import algorithms

AMOUNT: int = 14
#array: list = [3, 5, 7, 2, 4, 1, 6]
array: list = [39, 3, 5, 7, 2, 4, 1, 6, 93, 12, 31, 13, 15, 65, 62]
#array: list = []
#heapSize = len(array)

#array: list = [39, 3, 5, 7]
#array: list = [39, 3, 5, 7, 2, 4, 1, 6, 93, 12, 31, 13, 15, 32]
#array: list = [9, 4, 3, 8, 10, 2, 5]
sortedArray: list = []
#array: list = [ 1, 2, 3, 4, 5, 6, 7]
#random.shuffle(array)

#array: list = ["aa", "ffff", "b", "fdscs", "fdsfsdf", "eeweee", "opopop", "gbvv", "plpllp", "bvnc", "lokofdjo"]
pointerArray: list = []

def BobbleSort(array: list):
    temp: any = 0
    for i in range(0, AMOUNT):
        for j in range(i):
            if(array[i] < array[j]):
                temp = array[pointerArray[i]]
                array[pointerArray[i]] = array[pointerArray[j]]
                array[pointerArray[j]] = temp

def DrawHeapSort2(array: list):
    print(F"""
                 {array[0]}
                / \\
               {array[1]}   {array[2]}
              /\\   /\\
             {array[3]}  {array[4]} {array[5]}  {array[6]}
        {array[7]}  {array[8]} {array[9]}  {array[10]} {array[11]}  {array[12]} {array[13]}  {array[14]}
             
    """)

""" def DrawHeapSort(array: list):
    j = 0
    height = 20
    width = 15
    print("\033[{0};{1}H{2}".format(50, 15, F"{array[0]} \n"))
    for i in range(1,length):
        width += 3
        print("\033[{0};{1}H{2}".format(height, width, array[i]))
        if(i == j * 2 + 2):
            width = 15
            
            j = j * 2 + 2 """

""" def HasLeftChild(i: int, j: int):
    print("dsffdsa", array[i], array[j])
    if(array[i] <= array[j]):
        #switch
        print("Switch", array[i], array[j])
        return True
    return False

def HasLeft(i: int):
    if(i*2+1 < length):
        return True
    return False

def HasRightChild(i: int, j: int):
    print("sdfs", array[i], array[j])
    if(array[i] <= array[j]):
        #switch
        print("Switch", array[i], array[j])
        return True
    return False

def HasRight(i: int):
    if(i*2+2 < length):
        return True
    return False

def MaybeSwap(x,y):
    if(array[x] < array[y]):
        tmp = array[x]
        array[x] = array[y]
        array[y] = tmp

def OldHeapSort(i: int):
    if(HasLeft(i)):
        MaybeSwap(i,i*2+1)
        OldHeapSort(i*2+1)
    if(HasRight(i)):
        MaybeSwap(i,i*2+2)
        OldHeapSort(i*2+2)
    return """

def HeapSort(array: list):
    InitHeap(array)
    heapSize = len(array)
    for i in range(1, len(array)):
        #sortedArray.append(array[0])
        #temp = array[0]
        #array[0] = array[i]
        #array[i] = temp
        heapSize = heapSize - 1
        print("heap", heapSize)
        Heapify(array, i)

def InitHeap(array: list):
    length = len(array)    
    for i in range(0,math.floor(length / 2)):
        Heapify(array, i)

def Heapify(array: list, i: int):
    length = len(array)
    largest: int
    l = 2 * i + 1
    r = 2 * i + 2

    if(l < length and array[l] > array[i]):
        largest = l
    else:
        largest = i
    
    if(r < length and array[r] > array[largest]):
        largest = r
    
    if(largest != i):
        temp: any
        temp = array[i]
        array[i] = array[largest]
        array[largest] = temp
        Heapify(array, largest)

def Split(lists: list):
    middle = int((len(lists)) / 2)
    return lists[:middle], lists[middle:]

def Split2(lst):
    return [lst[i:i + 1] for i in range(0, len(lst), 1)]


def MergeSort():
    middle = int((len(array)) / 2)

    #Splitter2(array, 0)
    Splitter(array[:middle], 0)
    #Splitter(array[middle:], 0)

arr = []
def Splitter(array: list, i: int):  
    
    arr = Split(array)

    if(len(arr) <= 0):
        print('done')
        return
    print(arr)

    Splitter(arr[1], i + 1)

def Splitter2(array: list, i: int):
    arr: list = Split(array)
    for j, item in enumerate(arr):
        if(i >= len(item)): return
        print("j", item)
        arr2: list = Split(item)
        left = arr2[1][0]
        right = arr2[0][0]
        print("Left", left, "Right", right)


        Splitter2(arr, i + 1)


    
   

def InitArray():  
    for i in range(AMOUNT + 1):
        pointerArray.append(i)

        array.append(random.randrange(1, 100))
           
    print(array)

#InitArray()

#DrawHeapSort2(array)
print(array)
print("---------------")
MergeSort()
print(array)
#HeapSort(array)
#DrawHeapSort2(array)



#BobbleSort(array) 
#100     0.01832345
#1000    0.0349945
#10.000  1.167843685
#20.000  4.012274303
#50.000  27.123984463
#100.000 123.168452597