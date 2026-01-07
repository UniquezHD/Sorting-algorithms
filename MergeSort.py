array: list = [39, 3, 5, 7, 2, 4, 1, 6, 93, 12, 31, 13, 15, 65, 62]

def MergeSort(array):
    if(len(array) == 1):
        return

    middle = int((len(array)) / 2)

    newArrayLeft = array[:middle]
    newArrayRight = array[middle:]

    print(newArrayLeft, newArrayRight)

    MergeSort(newArrayLeft)

    MergeSort(newArrayRight)

    Merge(array)

def Merge(leftArray: list, rightArray: list):
    temp = []
    #print("Merge", array)

print(array)
print("---------------")
MergeSort(array)
print(array)
