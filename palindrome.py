def palindrome(k) :
    s = 0
    e = len(k) - 1
    while s < e :
        if (k[s]!=k[e]) :
            return False
        s += 1
        e -= 1
    return True
k = ("H","I","B")

if palindrome(k) :
    print("The tuple is a palindrome")
else :
    print("The tuple is not a palindrome")