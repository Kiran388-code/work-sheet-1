z = [66,33,22,88,66,97,55]
first = second = float('-inf')
for num in z:
    if num >first:
        second = first
        first = num
    elif first > num > second:
        second = num
if second != float('-inf'):
    print("Second largest number is:", second)