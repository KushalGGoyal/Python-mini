import string
import secrets
length = int(input("Enter length of password :"))
if length <= 4:
    print("Length must be ateast 4")
else:
    uppercase = secrets.choice(string.ascii_uppercase
                               )
    lowercase=secrets.choice(string.ascii_lowercase
                             )
    digits=secrets.choice(string.digits

    )
    special=secrets.choice("!@#$%^&*()_+")
    characters=string.ascii_letters+string.digits+"!@#$%^&*()_+"

    remaining=''.join(
        secrets.choice(characters)
        for _ in range (length-4)


    )
    password=uppercase+lowercase+digits+special+remaining
    print("Password:",password
          )


    