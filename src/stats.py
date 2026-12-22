def mean(elements:list):
    if len(elements) !=0:
        return (sum(elements)/len(elements))
    else: return 0

print(mean([1, 2, 3, 4, 5]))