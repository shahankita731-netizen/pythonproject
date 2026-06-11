
text = "System error detected, error code 404"
position = text.find("error")
print(position)


email = input("Enter email: ")

if email.endswith("@gmail.com"):
    print("Valid Gmail address")
else:
    print("Invalid email")


message = "Get free stuff, free gifts and free coupons now!"
count = message.count("free")
print(count)


url = input("Enter URL: ")

if url.startswith("https"):
    print("Secure URL")
else:
    print("Not Secure")


resume = input("Enter resume text: ")
 
if "Python" in resume:
    print("Python skill found")
else:
    print("Python not found")


message = "Transaction FAILED due to low balance"
position = message.index("FAILED")
print(position)


file_name = 'budget_report.pdf'
# Using string slicing to check the last 4 characters
is_pdf = file_name[-4:] == '.pdf'
print(is_pdf)

phone_number = '+977-9841123111'
print(phone_number.startswith('+977'))

url = 'https://www.moha.gov.np/'
# Government websites usually end with .gov.np/
print(url.endswith('.gov.np/'))

feedback = '  Great service!  '
cleaned_feedback = feedback.strip()
print(cleaned_feedback)

message = "I hate this, hate it completely"
censored_message = message.replace('hate', '****')
print(censored_message)


filename = '///student_records.pdf'
cleaned_filename = filename.lstrip('/')
print(cleaned_filename)

price_data = 'Price: $120.33 '
# rstrip() removes trailing whitespace; replace() removes the symbol
cleaned_price = price_data.rstrip().replace('Price: $', '')
print(cleaned_price)

phone = '+977 984-123-4567'
# Removing dashes and spaces to keep only digits (and the +)
only_digits = phone.replace('-', '').replace(' ', '')
print(only_digits)

csv_data = 'Aarav,22,Kathmandu,Computer Science'
fields = csv_data.split(',')

for field in fields:
    print(field)