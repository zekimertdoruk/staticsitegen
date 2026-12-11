from sys import argv
import os
from pathlib import Path
from dir_copy import dir_copy
from generate_content import generate_pages_recursive

def main():
    if len(argv) != 1:
        basepath = argv[1]
    else:
        basepath = "/"
    dir_copy("./static","./docs")
    generate_pages_recursive(basepath,"./content","./template.html","./docs")

main()