from functools import reduce

arr = [1 ,2 ,4, 6, 8]
map_result = list(map(lambda x : x**2 , arr))
result = list(filter(lambda x : x%2== 0 , arr))

print(result)
print(map_result)
print(map_result)
