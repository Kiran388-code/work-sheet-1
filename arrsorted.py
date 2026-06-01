x = [1,2,3,4,5,6,7,8,9,10]
is_sorted = True
for i in range(len(x)-1):
    if x[i] > x[i+1]:
        is_sorted = False
        break       
if is_sorted:
    print("The array is sorted.")