from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(block: str) -> BlockType:
    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE
    if re.fullmatch(r"#{1,6} .[\s\S]*",block) is not None:
        return BlockType.HEADING
    lines = block.split("\n")
    quote = True
    unordered = True
    ordered = True
    num = 1
    for line in lines:
        if not line.startswith(">"):
            quote = False
        if not line.startswith("- "):
            unordered = False
        if line.startswith(f"{num}. "):
            num += 1
        else:
            ordered = False
    if quote:
        return BlockType.QUOTE
    if unordered:
        return BlockType.UNORDERED_LIST
    if ordered:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH