import os
import utils

def include(file_name):
    file = file_name[1:-1]
    
    file_content = read_file_from_path(file)
    utils.INCLUDED_FILES.update({f'{file}': f'{file_content}'})

def read_file_from_path(filename):
    # Normalize path
    filename = filename.lstrip("/\\")  # remove leading slashes for PATH lookup

    # 1. Absolute or relative path on disk
    if os.path.isabs(filename) or os.path.dirname(filename).startswith((".", "..")):
        if os.path.isfile(filename):
            with open(filename, "r", encoding="utf-8") as f:
                return f.read()
        raise FileNotFoundError(f"{filename} not found.")

    # 2. Current working directory
    if os.path.isfile(filename):
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()

    # 3. Search inside each PATH entry
    for path_dir in os.environ.get("PATH", "").split(os.pathsep):
        candidate = os.path.join(path_dir, filename)
        if os.path.isfile(candidate):
            with open(candidate, "r", encoding="utf-8") as f:
                return f.read()
    raise FileNotFoundError(f"{filename} not found in cwd or PATH.")

import re

def extract_annotation(code: str, block_name: str) -> str:
    """
    Extracts @something(...) annotations that appear immediately after the given block name,
    stopping when a new block definition (like xyz:) is encountered.

    :param code: The code string containing blocks and annotations.
    :param block_name: The block name to search for (e.g., 'end:').
    :return: Annotation lines after the block, joined with newlines, or '' if none found.
    """
    block_name_pattern = re.escape(block_name.strip())

    # Find the block
    block_match = re.search(rf"^{block_name_pattern}", code, re.MULTILINE)
    if not block_match:
        return ""

    start_pos = block_match.end()

    # Slice code after the block
    remaining_code = code[start_pos:]

    # Stop at next block definition (line ending with :)
    stop_match = re.search(r"^\s*\w+:", remaining_code, re.MULTILINE)
    if stop_match:
        remaining_code = remaining_code[:stop_match.start()]

    # Collect annotations inside this slice
    annotations = re.findall(r"@\w+\([^)]*\)", remaining_code)

    if annotations:
        return "\n".join(annotations) + "\n"
    return ""

def do_includes(block: str):
    
    code = extract_annotation(utils.DATA, block)
    line_array = code.splitlines()
    
    for line in line_array:
        if line.startswith("@do"):
            import execute_includes
            
            file_name = line.replace("@do", '').strip()
            execute_includes.do(file_name)
            
        elif line.startswith("@times"):
            import execute_includes
            
            file_name = line.replace("@times", '').strip()
            execute_includes.times(file_name)
            
        elif line.startswith("@end"):
            import execute_includes
            
            file_name = line.replace("@end", '').strip()
            execute_includes.end(file_name)
            
def include_files(code: str):
    code_array = code.splitlines()
    for line in code_array:
        if "@include" in line:
            file_name = line.replace("@include", '').strip()
            include(file_name)

# print(read_file_from_path("/plan/index.html")) Worked folder on system path
# print(read_file_from_path("mechvibes.bat")) Worked file on system path
# print(read_file_from_path("apps.crs")) Worked file in same dir
# print(read_file_from_path(r"C:\ngrok\plan\1.html")) also worked with direct path
# the file is on "C:\ngrok\plan\index.html" and ngrok is on path