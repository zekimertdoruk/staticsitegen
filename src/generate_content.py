import os
from markdown_to_html_node import markdown_to_html_node
from htmlnode import HTMLNode
from extract_title import extract_title

def generate_page(basepath,from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as mk_file:
        content = mk_file.read()
        with open(template_path) as template_file:
            template = template_file.read()
            html = markdown_to_html_node(content).to_html()
            title = extract_title(content)
            template_with_title = template.replace("{{ Title }}",title)
            full_html = template_with_title.replace("{{ Content }}",html)
            full_html_basepath = full_html.replace("href=\"/",f"href=\"{basepath}").replace("src=\"/",f"src=\"{basepath}")
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            with open(dest_path, "w") as dest_file:
                dest_file.write(full_html_basepath)

def generate_pages_recursive(basepath,dir_path_content, template_path, dest_dir_path):
    for path in os.listdir(dir_path_content):
        full_path = os.path.join(dir_path_content,path)
        dest_path = os.path.join(dest_dir_path,path)
        if os.path.isfile(full_path):
            if path.split(".")[-1] == "md":
                dest_html_path = os.path.join(dest_dir_path,path.split(".")[0]+".html")
                generate_page(basepath,full_path,template_path,dest_html_path)
        else:
            generate_pages_recursive(basepath,full_path,template_path,dest_path)