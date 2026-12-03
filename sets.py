num = {20, 10, 40, 50, 30}
print(num)

# print(num[0]) #typeError

num.add(12)
print(num)

num.update([60, 70, 80])
print(num)

num.remove(12)
print(num)

num.discard(80)
print(num)

num.pop()
print(num)

num.clear()         #clears entire set and prints empty set()
print(num)

A = {1, 2, 3, 4}
B = set([3, 4, 5, 6])

print(A.union(B))
print(A | B)     #Another method to print UNION

print(A.intersection(B))
print(A & B)     #Another method to print INTERSECTION

print(A.symmetric_difference(B))
print(A ^ B)     #Another method to print Symmetric_difference





X = {1,2}
Y = {1, 2, 3, 4}
Z = {5, 6}

print(X.issubset(Y))
print(Y.issuperset(X))
print(X.isdisjoint(Z))


frost = frozenset([2, 2, 2, 1])
print(frost)