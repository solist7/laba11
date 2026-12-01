def min_max_one_pass(lst):
    if not lst:
        raise ValueError('pusto')
    mn = mx = lst[0]
    for x in lst[1:]:
        if x < mn:
            mn = x
        elif x > mx:
            mx = x
    return mn,mx
def min_max_builtin(lst):
    return min(lst),max(lst)
lst = [4,-2,9,0,7]
print(min_max_one_pass(lst))
print(min_max_builtin(lst))
