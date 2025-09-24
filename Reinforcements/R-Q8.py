# Python allows negative integers to be used as 
# indices into a sequence,such as a string. If 
# string s has length n, and expression s[k] is 
# used for index −n≤k<0,what is the equivalent
# index j≥ 0such thats[j] referencesthe same element?


s="Behroz"
n = len(s) #6

index_N=[-6,-1,-4]


# for k in index_N:
#     j=n+k
#     print(f"for index: {k} the output will be: {s[j]} , same as index s[{j}] ")


print([(f"for index: {k} the output will be: {s[n+k]} , same as index s[{n+k}]") for k in index_N ])










