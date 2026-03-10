for num in range(251):
    if num <2 :
        print(num, "- Not Prime")
    else:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, "- Prime")
        else:
            print(num, "- Not Prime")        