def romaninput(romaninput):
    roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}

    result = 0
    for i in range(len(romaninput) - 1):
        if roman[romaninput[i]] < roman[romaninput[i + 1]]:
            result -= roman[romaninput[i]]
        else:
            result += roman[romaninput[i]]
        return result + roman[romaninput[-1]]
    
roman = input("Enter a Roman numeral: ")
print(f"The integer value of {roman} is: {romaninput(roman)}")