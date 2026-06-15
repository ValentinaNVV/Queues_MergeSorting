import random
import timeit

# Класс очередь (Queue) с методами enqueue, dequeue, is_empty и peek
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            raise IndexError("Очередь пуста")

    def is_empty(self):
        return len(self.items) == 0

    def peek(self):
        if not self.is_empty():
            return self.items[0]
        else:
            raise IndexError("Очередь пуста")
        
# Пример использования:
queue = Queue()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
print("Первый элемент очереди:", queue.peek()) 
print("Извлеченный элемент:", queue.dequeue()) 
print("Очередь пуста?", queue.is_empty())
print()

# 01. Моделируем процесс обработки задач в очереди
queue = Queue()
queue.enqueue(("Задача 1", 5))
queue.enqueue(("Задача 2", 3))
queue.enqueue(("Задача 3", 1))

time = 0
while not queue.is_empty():
    task, duration = queue.dequeue()
    time += duration
    print(f"{task} завершена за {duration} мин")
print(f"Общее время обработки: {time} мин")
print()

# 02. функцию для реализации сортировки слиянием (MergeSort)
def merge_sort(arr):
    
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        merge_sort(left_half)
        merge_sort(right_half)
        i = j = k = 0

        # Слияние двух половин
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        # Проверка остатков
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1
        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1

# Пример использования:
arr = [38, 27, 43, 3, 9, 82, 10]
merge_sort(arr)
print("Отсортированный массив:", arr) 

# Сортировка пузырьком
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# 03. Сравнение времени
sizes = [10, 100, 500]
times_merge_sort = []
times_bubble_sort = []

print()
print('Сравнение времени сортировки слиянием и пузырьком:')
for size in sizes:
    test_arr = [random.randint(1, 1000) for i in range(size)]

    t1 = timeit.timeit(lambda: merge_sort(test_arr.copy()), number=100)
    t2 = timeit.timeit(lambda: bubble_sort(test_arr.copy()), number=100)

    times_merge_sort.append(t1)
    times_bubble_sort.append(t2)

    print(f"Размер {size}:")
    print(f"  Слиянием:     {t1:.5f} сек")
    print(f"  Пузырьком:    {t2:.5f} сек")
    print()