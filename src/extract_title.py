import re

def extract_title(markdown: str) -> str:
    find_title = re.findall(r"(?:^|\s)# (.*)",markdown.strip())
    if len(find_title) == 0:
        raise Exception("markdown doesn't have a title")
    return find_title[0]