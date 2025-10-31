def  decimal_to_binary(n):
    binary_num =''
    while n//2!=0:
        remainder = n%2
        n= n//2
        binary_num = str(remainder)+binary_num
    return binary_num

def binary_to_decimal(binary_str):
    bs_len = len(binary_str)
    binary_int = int(binary_str)
    result = 0 

    for i in range(bs_len):
        result+=(binary_int%10 ) * 2**i
        binary_int = binary_int//10
    return result 

print(binary_to_decimal('101'))

 