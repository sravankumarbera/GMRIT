n = int(input("Enter the number of elements in the list: "))
lst = []
for i in range(n):
    element = int(input(f"Enter element {i+1}: "))
    lst.append(element)
k = int(input("Enter the number of positions to rotate the list: "))
rotated_lst = lst[k:] + lst[:k]
print("Original list:", lst)
print("Rotated list:", rotated_lst)