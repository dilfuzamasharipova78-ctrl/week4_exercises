def next_collatz(n):
    if n%2==0:
        return n/2
    else:
        return 3*n+1

def collatz_length(n):
    counter=0
    while n!=1:
        counter+=1
        n=next_collatz(n)
    return counter

def max_in_collatz(n):
    maximum=n
    while n!=1:
        n=next_collatz(n)
        if n>maximum:
            maximum=n
    return maximum

def print_collatz_sequence(n, max_steps):
    for i in range(max_steps+1):
        print(f'{i} number: {n}') 
        n=next_collatz(n)
        if n==1:
            break

print(collatz_length(15))
print(collatz_length(16))
print(collatz_length(17))
print(max_in_collatz(27))
print_collatz_sequence(19,10)                 