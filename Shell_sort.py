def shell_sort(arr):
    size=len(arr)
    gap=size//2 #floor division which gives integer value

    while gap > 0 :
        for i in range (gap,size):
            anchor=arr[i]
            j=i
            while j>=gap and arr[j-gap]>anchor:
                arr[j]=arr[j-gap]
                j-=gap
            arr[j]=anchor
        gap=gap//2
    
arr=[21,38,29,17,4,25,11,32,9]
shell_sort(arr)
print(arr)