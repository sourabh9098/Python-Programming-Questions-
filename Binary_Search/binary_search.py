a = [ 10 , 20 , 30 , 40, 42 , 45 , 50 ,58, 60 , 62 , 65 , 67 , 69, 70 , 80 , 90  , 100 , 120 , 130 , 135 , 140 , 145 , 148 , 150 , 152 , 155 , 156 , 157 , 158 , 160 , 162 , 165 , 168 ]
# a = [10, 20, 30, 40, 50, 60, 70]
target = 200
target = 145
target = -10
# target = 60
start = 0 
middle = len(a)//2
end = len(a)-1

def binary_search(a , target ):
    start = 0 
    middle = len(a)//2
    end = len(a)-1

    while  start <= end : 
        if a[start] == target  :
            return "Elmnt Found at idx :- " , start , a[start] 
        
        elif a[end] == target :
            return "Elmnt found at idx :- " , end , a[end]
        
        elif a[middle] == target:
            return "Element found at index :- " , middle , a[middle]

        elif target < a[middle] :
            end = middle

        elif target > a[ middle ] :
            start = middle

        middle = (start + end) // 2
    return "Not found"


print(binary_search(a , 100))