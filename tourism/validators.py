
import re
from datetime import date

def valid_email(value):
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    return bool(re.fullmatch(pattern, value.strip()))

def valid_indian_phone(value):
    pattern = r"[6-9]\d{9}"
    return bool(re.fullmatch(pattern, value.strip()))

def valid_dates(check_in, check_out):
    return check_in >= date.today() and check_out > check_in

def valid_booking_code(value):
    pattern = r"BK-\d{4}-\d{4,}"
    return bool(re.fullmatch(pattern, value.strip()))

email = input("Enter email: ")
phone = input("Enter Indian phone number: ")
check_in = date.fromisoformat(input("Enter check-in date (YYYY-MM-DD): "))
check_out = date.fromisoformat(input("Enter check-out date (YYYY-MM-DD): "))
booking_code = input("Enter booking code: ")

print("Valid Email:", valid_email(email))
print("Valid Phone:", valid_indian_phone(phone))
print("Valid Dates:", valid_dates(check_in, check_out))
print("Valid Booking Code:", valid_booking_code(booking_code))
