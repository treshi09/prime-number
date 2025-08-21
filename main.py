#Write a program to print all the prime numbers which come in the range entered by the user?

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))
for i in range(start, end + 1):
    if i > 1: # Prime numbers are greater than 1
        for j in range(2, i):
            if (i % j == 0):
                break
        else:
            print("This is a prime number",i)