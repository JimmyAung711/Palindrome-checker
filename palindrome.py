string = input('Enter a palindrome: ').lower()

def palindromeChecker(letter):
          if str(letter) == str(letter)[::-1]:
                    return True
          else:
                    return False
          
print(palindromeChecker(string))