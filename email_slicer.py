email = input("Enter your email address: ")

if "@" in email and "." in email:
    username = email[:email.index("@")]
    domain = email[email.index("@") + 1:]

    print("\n--- Email Slicer Output ---")
    print("Username :", username)
    print("Domain   :", domain)
else:
    print("Invalid Email Address")
