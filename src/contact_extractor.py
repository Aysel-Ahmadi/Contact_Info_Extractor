import re


def extract_emails(text):
    email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

    emails = re.findall(email_pattern, text)

    return emails


def extract_phones(text):
    phone_pattern = r'(?<!\d)(?:09\d{9}|\+989\d{9})(?!\d)|(?<!\d)0\d{2,3}-\d{7,8}(?!\d)|(?<!\d)\(0\d{2,3}\)\s?\d{7,8}(?!\d)'

    phones = re.findall(phone_pattern, text)

    return phones