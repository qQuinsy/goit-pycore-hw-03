import random


def get_numbers_ticket(min, max, quantity): # перевірка коректності вхідних параметрів

    if (
        min < 1 or
        max > 1000 or
        min > max or
        quantity < 1 or
        quantity > (max - min + 1)
    ):
        return []
    
    numbers = random.sample(range(min, max + 1), quantity)  # генерація унікальних випадкових чисел у заданому діапазоні

    return sorted(numbers) # повертаємо відсортований список чисел


if __name__ == "__main__":
    lottery_numbers = get_numbers_ticket(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)