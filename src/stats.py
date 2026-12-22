def mean(elements:list):

    """ Return the average. 
        return 0 if the list is empty """

    if len(elements) !=0:
        return round(float(sum(elements)/len(elements)), 2)

    else: return 0

print(mean([1, 2, 3, 4, 5]))