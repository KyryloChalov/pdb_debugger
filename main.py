import threading
import pdb

def factorial(n):
   # визначаємо точку зупинки для налагодження
   pdb.set_trace()
   if n == 0: # спочатку було (if n == 1), це видавало помилку для факторіалу 0, оскільки 0! = 1
       return 1
   else:
       return n * factorial(n - 1)

def calculate_factorial(num):
   result = factorial(num)
   print(f"Факторіал числа {num} становить {result}")

def main():
   numbers = [0, 5]
   threads = []

   for number in numbers:
       thread = threading.Thread(target=calculate_factorial, args=(number,))
       threads.append(thread)
       thread.start()

   for thread in threads:
       thread.join()

if __name__ == "__main__":
   main() 