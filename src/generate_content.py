import os
from markdown_to_html_node import markdown_to_html_node
from htmlnode import HTMLNode
from extract_title import extract_title

def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as mk_file:
        content = mk_file.read()
        with open(template_path) as template_file:
            template = template_file.read()
            html = markdown_to_html_node(content).to_html()
            title = extract_title(content)
            template_with_title = template.replace("{{ Title }}",title)
            full_html = template_with_title.replace("{{ Content }}",html)
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            with open(dest_path, "w") as dest_file:
                dest_file.write(full_html)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    pass