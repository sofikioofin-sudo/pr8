def check_order(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True

arrays = [
    ['a', 'b', 'c'], 
    ['a', 'c', 'b'], 
    ['d', 'e', 'f'], 
    ['x', 'y', 'z'], 
    ['m', 'n', 'o']
]
for i in range(len(arrays)):
    if check_order(arrays[i]):
        print(f"Массив {i} в алфавитном порядке")
        break
else:
    print("Отрицательный ответ: нет массивов в алфавитном порядке")
