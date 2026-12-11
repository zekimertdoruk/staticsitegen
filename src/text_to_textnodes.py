from node_splitter import split_nodes_link,split_nodes_image,split_nodes_delimiter
from textnode import TextNode,TextType

def text_to_textnodes(text: str) -> list[TextNode]:
    initial_textnode = [TextNode(text,TextType.TEXT)]
    image_split = split_nodes_image(initial_textnode)
    link_split = split_nodes_link(image_split)
    bold_split = split_nodes_delimiter(link_split,"**",TextType.BOLD)
    italic_split = split_nodes_delimiter(bold_split,"_",TextType.ITALIC)
    code_split = split_nodes_delimiter(italic_split,"`",TextType.CODE)
    return code_split