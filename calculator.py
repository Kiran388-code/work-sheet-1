def calculator(number):
    if len(number) == 0:
        return {
            "mean" : 0,
            "max" : None,
            "min" : None,
            "count" : 0
        }
    return {
        "mean" : sum(number) / len(number),
        "max" : max(number),
        "min" : min(number),
        "count" : len(number)
    }    
print(calculator([1,2,3,4,5]))
print(calculator([]))