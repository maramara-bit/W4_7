def main():
    print("Program starting.\n")
    print("Check multiplicative persistence.")
    num1 = input("Insert an integer: ")
    step = 0
    while len(num1) > 1:
        step += 1
        product = 1
        for n in range(len(num1)):
            number = int(num1[n])
            product = product * number
            if n == len(num1) - 1:
                print(number, end="")
            else:
                print(f"{number} * ", end="")
        print(f" = {product}")
        num1 = str(product)
    print("No more steps.\n")
    print(f"This program took {step} step(s)\n")
    print("Program ending.")

if __name__=="__main__":
    main()
