#Question 3 : E-Commerce Shipping Address Formatter
def format_address(street, city, province, postal_code):
    address = f"Street: {street}, City: {city}, {province} ({postal_code})"
    return address


print(format_address("Jl. Merdeka", "Bandung", "West Java", "40123"))