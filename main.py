import numpy as np



#Завдання 1
arr1 = np.arange(10, 20)

sum_arr1 = np.sum(arr1)
mean_arr1 = np.mean(arr1)
min_arr1 = np.min(arr1)
max_arr1 = np.max(arr1)

print("Масив:", arr1)
print("Сума:", sum_arr1)
print("Середнє:", mean_arr1)
print("Мінімум:", min_arr1)
print("Максимум:", max_arr1)



#Завдання 2
arr2 = np.random.rand(1000)

sum_arr2 = np.sum(arr2)
mean_arr2 = np.mean(arr2)
min_arr2 = np.min(arr2)
max_arr2 = np.max(arr2)

print("Сума:", sum_arr2)
print("Середнє:", mean_arr2)
print("Мінімум:", min_arr2)
print("Максимум:", max_arr2)



#Завдання 3
arr3 = np.arange(1, 26).reshape(5, 5)

second_column = arr3[:, 1]
second_row = arr3[1, :]
flattened = arr3.flatten()

print("Масив 5x5:\n", arr3)
print("Другий стовпець:", second_column)
print("Другий рядок:", second_row)
print("Одномірний масив:", flattened)



#Завдання 4
arr4 = np.random.rand(500000)

sum_arr4 = np.sum(arr4)
mean_arr4 = np.mean(arr4)
min_arr4 = np.min(arr4)
max_arr4 = np.max(arr4)

print("Сума:", sum_arr4)
print("Середнє:", mean_arr4)
print("Мінімум:", min_arr4)
print("Максимум:", max_arr4)
