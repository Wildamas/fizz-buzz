def fizzbuzz_value(num):
   if num % 3 == 0 and num % 5 == 0:
       return "Fizz-Buzz"
   elif num % 3 == 0:
       return "Fizz"
   elif num % 5 == 0:
       return "Buzz"
   else:
       return str(num)
   
def run_fizzbuzz():
  number =1 # starting point
  while number <= 100:
     print(fizzbuzz_value(number))
     number += 1 # increment value


# Run the program
run_fizzbuzz()
