import timeit
import random


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def timsort(arr):
    """Використовує вбудований sorted() Python, який реалізує Timsort."""
    return sorted(arr)


# --- Додаткове завдання ---

def merge_k_lists(lists):
    """Об'єднує k відсортованих списків у один відсортований список."""
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]

    mid = len(lists) // 2
    left = merge_k_lists(lists[:mid])
    right = merge_k_lists(lists[mid:])

    return merge(left, right)


def run_benchmarks():
    sizes = [100, 1_000, 10_000, 50_000]

    # Різні типи наборів даних
    def make_random(n):
        return [random.randint(0, 1_000_000) for _ in range(n)]

    def make_sorted(n):
        return list(range(n))

    def make_reversed(n):
        return list(range(n, 0, -1))

    def make_partially_sorted(n):
        arr = list(range(n))
        # Перемішуємо 10% елементів
        swaps = n // 10
        for _ in range(swaps):
            i, j = random.randint(0, n - 1), random.randint(0, n - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr

    datasets = {
        "Випадковий": make_random,
        "Відсортований": make_sorted,
        "Зворотний": make_reversed,
        "Частково відсортований": make_partially_sorted,
    }

    number_of_runs = 5

    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 80)

    for dataset_name, generator in datasets.items():
        print(f"\n{'─' * 80}")
        print(f"Набір даних: {dataset_name}")
        print(f"{'─' * 80}")
        print(f"{'Розмір':>10} | {'Злиттям (с)':>14} | {'Вставками (с)':>14} | {'Timsort (с)':>14}")
        print(f"{'─' * 10}-+-{'─' * 14}-+-{'─' * 14}-+-{'─' * 14}")

        for size in sizes:
            data = generator(size)

            # Сортування злиттям
            time_merge = timeit.timeit(lambda: merge_sort(data), number=number_of_runs)

            # Сортування вставками — пропускаємо для великих масивів (занадто повільно)
            if size <= 10_000:
                time_insertion = timeit.timeit(lambda: insertion_sort(data), number=number_of_runs)
                insertion_str = f"{time_insertion:.6f}"
            else:
                insertion_str = "   (пропущено)"

            # Timsort (вбудований sorted)
            time_timsort = timeit.timeit(lambda: timsort(data), number=number_of_runs)

            print(f"{size:>10} | {time_merge:>14.6f} | {insertion_str:>14} | {time_timsort:>14.6f}")

    print(f"\n{'=' * 80}")
    print("Кількість запусків для кожного тесту:", number_of_runs)
    print("=" * 80)


def demo_merge_k_lists():
    print("\n" + "=" * 80)
    print("ДОДАТКОВЕ ЗАВДАННЯ: merge_k_lists")
    print("=" * 80)

    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print(f"Вхідні списки: {lists}")
    print(f"Відсортований список: {merged_list}")

    lists2 = [[1, 10, 20], [5, 15, 25], [3, 8, 12], [0, 7, 50]]
    merged_list2 = merge_k_lists(lists2)
    print(f"\nВхідні списки: {lists2}")
    print(f"Відсортований список: {merged_list2}")


if __name__ == "__main__":
    run_benchmarks()
    demo_merge_k_lists()
