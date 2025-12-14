def binary_search_decimal(arr, x) -> tuple(int, int):
    if not arr:
        return (0, None)

    low = 0
    high = len(arr) - 1
    mid = 0
    count = 0
    boundary = None
 
    while low <= high:
        count += 1
        mid = (high + low) // 2
 
        # якщо x більше за значення посередині списку, ігноруємо ліву половину
        if arr[mid] < x:
            low = mid + 1
 
        # якщо x менше за значення посередині списку, ігноруємо праву половину
        elif arr[mid] > x:
            boundary = arr[mid]
            high = mid - 1
 
        # інакше x присутній на позиції і повертаємо його
        else:
            return (count, arr[mid])
 
    # якщо елемент не знайдений
    return (count, boundary)


if __name__ == "__main__":
    # Тест 1: Точне знаходження
    arr1 = [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7]
    count, bound = binary_search_decimal(arr1, 4.4)
    print(f"Тест 1: count={count}, bound={bound}")  # (3, 4.4)
    
    # Тест 2: Верхня межа (елемент не знайдено, але є більший)
    arr2 = [1.1, 2.2, 3.3, 4.4, 5.5, 6.6, 7.7]
    count, bound = binary_search_decimal(arr2, 4.5)
    print(f"Тест 2: count={count}, bound={bound}")  # (3, 5.5)
    
    # Тест 3: Всі елементи менші
    arr3 = [1.1, 2.2, 3.3]
    count, bound = binary_search_decimal(arr3, 5.0)
    print(f"Тест 3: count={count}, bound={bound}")  # (2, None)
    
    # Тест 4: Всі елементи більші
    arr4 = [1.1, 2.2, 3.3]
    count, bound = binary_search_decimal(arr4, 0.5)
    print(f"Тест 4: count={count}, bound={bound}")  # (2, 1.1)
    
    # Тест 5: Порожній масив
    arr5 = []
    count, bound = binary_search_decimal(arr5, 1.0)
    print(f"Тест 5: count={count}, bound={bound}") 