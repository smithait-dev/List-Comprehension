num = int(input("Enter a number: "))
odd_numbers_under = [i for i in range(1, num) if i % 2 != 0]
odd_numbers_list = [i for i in range(1, num * 2) if i % 2 != 0]
print("Odd numbers under", num, ":", odd_numbers_under)
print("First", num, "odd numbers:", odd_numbers_list)
fruits = ["apple", "banana", "cherry", "mango", "grape"]
updated_fruits = [fruit.capitalize() for fruit in fruits]
print("Original fruits list:", fruits)
print("Updated fruits list:", updated_fruits)
