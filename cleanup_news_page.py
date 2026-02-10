
import os
import re

filepath = r"c:\Users\Administrator\Desktop\universty\university_news.html"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Sections to remove:
# 1. About University <section ... id="about">...</section>
# 2. Facts <section class="section facts-section">...</section>
# 3. Services <h3 class="section-title" ... E-Services</h3> ... (up to next section)
# 4. Leadership ...
# 5. Gallery ...

# Actually, the replace_file_content tool just now removed About and Facts and Hero Carousel parts.
# BUT I see I included those in the "TargetContent" of the previous call.
# The "ReplacementContent" was trimmed. 
# So the About and Facts sections MIGHT have been removed if they were part of that big block.
# Let's check what happened.
# The TargetContent in previous call ended with `</section>`.
# AND it included `<!-- 1. About University -->` and `<!-- 2. Facts and Figures -->`.
# So those are GONE. Good.

# Now we need to remove the Services, Leadership, and Gallery, leaving ONLY News.
# The News section starts at `<!-- 3. University News -->`.
# We want to KEEP `<!-- 3. University News -->` section content (the news grid).
# But we want to REMOVE `<!-- Services Section -->` which is INSIDE the news section in the original index.html file?
# In `index.html`:
# `<section class="section news-section" id="news">`
#    `<div class="container">`
#       `<h3>News</h3>`
#       `<div class="news-grid">...</div>`
#       `<h3>Services</h3>`  <-- WE NEED TO REMOVE THIS AND BELOW
#       `<div class="news-grid">...</div>`
#    `</div>`
# `</section>`

# So we need to cut out the Services part from within the News section.
content = re.sub(r'<!-- Services Section -->.*?<div class="news-grid">.*?</div>\s*</div>', '</div>', content, flags=re.DOTALL)

# Also remove Leadership and Gallery sections.
content = re.sub(r'<!-- 4. University Teachers -->.*?<section class="section faculty-section".*?</section>', '', content, flags=re.DOTALL)
content = re.sub(r'<!-- 5. University Gallery -->.*?<section class="section gallery-section".*?</section>', '', content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)
print("Cleaned up university_news.html")
