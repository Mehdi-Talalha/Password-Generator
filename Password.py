import random, string


def Generate_password(length):
    # take the charcters form the string module
    CHARACTERS = "".join(char for char in string.printable if char not in set(string.whitespace))
    # return the random password
    return ''.join(random.choice(CHARACTERS) for _ in range(length))

length = int(input("Enter the length of the Password: "))
if length < 8:
    print("Ivalide Length too short.")
elif length > 100:
    print("Invalide Length too long.")


pwd = Generate_password(length)
print(f"Your password is : {pwd}")