import re

def extract_emails(text):
    """
    Extracts all unique email addresses from the given text.
    """
    # Regex pattern for a typical email address
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    
    # Find all matches
    emails = re.findall(pattern, text)
    
    # Remove duplicates by converting to a set, then back to a sorted list
    unique_emails = sorted(list(set(emails)))
    
    return unique_emails

def process_file(input_path, output_path):
    """
    Reads from input_path, extracts emails, and writes to output_path.
    """
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        emails = extract_emails(content)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for email in emails:
                f.write(email + '\n')
        
        return len(emails)
    except Exception as e:
        print(f"Error: {e}")
        return 0

if __name__ == "__main__":
    # Quick test if run directly
    test_text = "Contact us at support@example.com or sales.dept@company.org. Test: invalid-email@.com"
    found = extract_emails(test_text)
    print(f"Extracted: {found}")
    print(f"Total: {len(found)}")
