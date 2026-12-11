import shutil
import os

def dir_copy(source: str,destination: str) -> None:
    if os.path.exists(destination):
        shutil.rmtree(destination)
    os.mkdir(destination)
    for path in os.listdir(source):
        source_path = os.path.join(source,path)
        destination_path = os.path.join(destination,path)
        dir_copy_helper(source_path,destination_path)

def dir_copy_helper(source: str,destination: str) -> None:
    if os.path.isfile(source):
        print(f"copied {source} to {destination}")
        shutil.copy(source,destination)
    else:
        print(f"copied {source} to {destination}")
        os.mkdir(destination)
        for path in os.listdir(source):
            source_path = os.path.join(source,path)
            destination_path = os.path.join(destination,path)
            dir_copy_helper(source_path,destination_path)