# Question 7 : New Account Username Generator
def create_username(full_name, birth_year):
    first_name = full_name.split()[0].lower()
    last_digits = str(birth_year)[-2:]

    username = first_name + last_digits
    return username


print(create_username("Soukouna Djiegui", 1998))