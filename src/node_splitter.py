from textnode import TextNode,TextType
from extract_markdown import extract_markdown_images,extract_markdown_links

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        if delimiter not in node.text:
            new_nodes.append(node)
            continue
        split_text = node.text.split(delimiter)
        if len(split_text) % 2 == 0:
            raise Exception("invalid Markdown syntax,couldn't find matching delimiter")
        in_delimiter = False
        for text_part in split_text:
            if len(text_part) == 0:
                in_delimiter = not in_delimiter
                continue
            new_node:TextNode
            if in_delimiter:
                new_node = TextNode(text_part,text_type)
            else:
                new_node = TextNode(text_part,TextType.TEXT)
            new_nodes.append(new_node)
            in_delimiter = not in_delimiter
    return new_nodes
            
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        matches = extract_markdown_images(node.text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        unprocessed_text = node.text
        for (alt_text,url) in matches:
            split_text = unprocessed_text.split(f"![{alt_text}]({url})",1)
            unprocessed_text = split_text[1]
            if split_text[0] != "":
                new_node1 = TextNode(split_text[0],TextType.TEXT)
                new_nodes.append(new_node1)
            new_node2 = TextNode(alt_text,TextType.IMAGE,url)
            new_nodes.append(new_node2)
        if unprocessed_text != "":
            new_node = TextNode(unprocessed_text,TextType.TEXT)
            new_nodes.append(new_node)
    return new_nodes

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        matches = extract_markdown_links(node.text)
        if len(matches) == 0:
            new_nodes.append(node)
            continue
        unprocessed_text = node.text
        for (text,url) in matches:
            split_text = unprocessed_text.split(f"[{text}]({url})",1)
            unprocessed_text = split_text[1]
            if split_text[0] != "":
                new_node1 = TextNode(split_text[0],TextType.TEXT)
                new_nodes.append(new_node1)
            new_node2 = TextNode(text,TextType.LINK,url)
            new_nodes.append(new_node2)
        if unprocessed_text != "":
            new_node = TextNode(unprocessed_text,TextType.TEXT)
            new_nodes.append(new_node)
    return new_nodes