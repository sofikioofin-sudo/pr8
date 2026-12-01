def check_order(arr: list) -> bool:
    if not isinstance(arr, list) or len(arr) > 100: 
        raise ValueError("Размер до 100 элементов")
    if not all(isinstance(c, str) and len(c) == 1 and 'a' <= c <= 'z' for c in arr): 
        raise ValueError("Только строчные латинские буквы")
    return arr == sorted(arr)

arrays = [
    ['a', 'c', 'b'],  
    ['d', 'e', 'f'],  
    ['x', 'y', 'z'],  
    ['m', 'n', 'o'],  
    ['z', 'a', 'b']   
]

for i, arr in enumerate(arrays):
    try:
        if check_order(arr):
            print(f"Массив {i} в алфавитном порядке")
            break
    except ValueError as e:
        print(f"Ошибка в массиве {i}: {e}")
else:
    print("Отрицательный ответ: нет подходящих массивов")
