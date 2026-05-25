import requests
import re
import os

def get_webpage_title(url):
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE)
        if match:
            return match.group(1).strip()
        else:
            return "Title not found"
    except requests.exceptions.RequestException as e:
        return f"Error fetching URL: {e}"

def save_title_to_file(title, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(title)
        print(f"Webpage title successfully saved to '{filename}'")
    except IOError as e:
        print(f"Error saving title to file: {e}")

if __name__ == "__main__":
    # Example usage
    target_url = "https://www.google.com"
    output_filename = "webpage_title.txt"

    print(f"Scraping title from: {target_url}")
    title = get_webpage_title(target_url)
    print(f"Scraped title: {title}")

    # Construct the full path for the output file
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_filepath = os.path.join(script_dir, output_filename)
    
    save_title_to_file(title, output_filepath)
