import re
from htmlnode import HTMLNode,ParentNode,LeafNode
from markdown_to_blocks import markdown_to_blocks
from block import block_to_block_type,BlockType
from textnode import TextNode,TextType,text_node_to_html_node
from text_to_textnodes import text_to_textnodes

def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                text = block.replace("\n"," ")
                node = ParentNode("p",text_to_children(text))
            case BlockType.HEADING:
                text = block.split(" ",1)[1]
                header_size = len(block.split(" ")[0])
                node = ParentNode(f"h{header_size}",text_to_children(text))
            case BlockType.QUOTE:
                quote_text = " ".join(re.findall(r"> ?(.*)",block))
                node = ParentNode("blockquote",text_to_children(quote_text))
            case BlockType.UNORDERED_LIST:
                lines = re.findall(r"- (.*)",block)
                list_elements = []
                for line in lines:
                    list_elements.append(ParentNode("li",text_to_children(line)))
                node = ParentNode("ul",list_elements)
            case BlockType.ORDERED_LIST:
                lines = re.findall(r"[1-9]\. (.*)",block)
                list_elements = []
                for line in lines:
                    list_elements.append(ParentNode("li",text_to_children(line)))
                node = ParentNode("ol",list_elements)
            case BlockType.CODE:
                code_text = block[4:-3]
                inter_node = LeafNode("code",code_text)
                node = ParentNode("pre",[inter_node])
        children.append(node)
    return ParentNode("div",children)

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    return list(map(text_node_to_html_node,text_nodes))
