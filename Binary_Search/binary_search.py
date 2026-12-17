a = [ 10 , 20 , 30 , 40, 42 , 45 , 50 ,58, 60 , 62 , 65 , 67 , 69, 70 , 80 , 90  , 100 , 120 , 130 , 135 , 140 , 145 , 148 , 150 , 152 , 155 , 156 , 157 , 158 , 160 , 162 , 165 , 168 ]
# a = [10, 20, 30, 40, 50, 60, 70]
target = 200
target = 145
target = -10
target = 60


def binary_search(a , target ):

    # Initialize starting and ending index
    start = 0 
    end = len(a)-1

    while  start <= end : 

        #calculate middle index
        middle = (start + end) // 2

        # check the start element is the target ?
        if a[start] == target  :
            return "Elmnt Found at idx :- " , start , a[start] 
        
        # check the end element is the target ?
        elif a[end] == target :
            return "Elmnt found at idx :- " , end , a[end]
        
        # check the middle element is the target ?
        elif a[middle] == target:
            return "Element found at index :- " , middle , a[middle]

        #Search in the left side array
        elif target < a[middle] :
            end = middle - 1

        # Search in the right half
        elif target > a[ middle ] :
            start = middle + 1

    # Return "Not found" if the target is not present
    return "Not found"


print(binary_search(a , 62))