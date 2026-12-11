import os
from pathlib import Path
from dir_copy import dir_copy
from generate_content import generate_pages_recursive

def main():
    working_dir = Path.cwd()
    public_path = os.path.join(working_dir, "public")
    static_path = os.path.join(working_dir, "static")
    content_path = os.path.join(working_dir,"content")
    template_path = os.path.join(working_dir,"template.html")
    dir_copy(static_path,public_path)
    generate_pages_recursive(content_path,template_path,public_path)

main()