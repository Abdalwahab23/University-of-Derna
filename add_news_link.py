
import os
import re

directory = r"c:\Users\Administrator\Desktop\universty"
link_html = '<li><a href="university_news.html" data-i18n="nav_news">News</a></li>'
target_marker = '<li><a href="index.html"' # We will insert before this, but after Dome Branch?
# In index.html, we have: Dome Branch, News, Home.
# Let's insert before Home.

def update_file_nav(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if link already exists
    if 'href="university_news.html"' in content:
        print(f"Skipping {os.path.basename(filepath)}: Link already exists.")
        return

    # Find the Home link to insert before
    if target_marker in content:
        # Insert BEFORE Home
        new_content = content.replace(target_marker, f'{link_html}\n                    {target_marker}')
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {os.path.basename(filepath)}")
    else:
        print(f"Skipping {os.path.basename(filepath)}: Could not find insertion point (Home link).")

def main():
    files = [f for f in os.listdir(directory) if f.endswith(".html")]
    for filename in files:
        # We manually updated index.html and university_news.html
        if filename in ["index.html", "university_news.html"]:
            continue
            
        filepath = os.path.join(directory, filename)
        update_file_nav(filepath)

if __name__ == "__main__":
    main()
