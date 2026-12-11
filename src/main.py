from file_handler import read_file
from contact_extractor import extract_emails, extract_phones
from report import display_report

def main():
    content = read_file()

    if content is None:
       return
    emails = extract_emails(content)
    phones = extract_phones(content)
    display_report(emails, phones)

if __name__ == "__main__":
  main()

