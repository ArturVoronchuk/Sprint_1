def digit_root(num):
    if num == 0:
        return 0
    return 1 + (num - 1) % 9

print(digit_root(4851))    
print(digit_root(97569))   
print(digit_root(889987))  
print(digit_root(7))       