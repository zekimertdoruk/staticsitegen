

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = []
    split_text = markdown.split("\n\n")
    for block in split_text:
        if block.strip() != "":
            blocks.append(block.strip())
    return blocks