with open("prime_numbers.txt", "w") as file:

    for num in range(251):

        # Numbers less than 2 are not prime
        if num < 2:
            result = f"{num} - Not Prime"

        else:
            is_prime = True

            # Check if the number can be divided by any number before it
            for i in range(2, num):
                if num % i == 0:
                    is_prime = False
                    break

            if is_prime:
                result = f"{num} - Prime"
            else:
                result = f"{num} - Not Prime"

        print(result)              # shows output in terminal
        file.write(result + "\n")  # writes to txt file