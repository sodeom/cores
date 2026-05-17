import utils
import runcode
from coderunner import run_block, run_thread_block
import app

def do(filename):
    filename = clean_name(filename)
    data = utils.INCLUDED_FILES.get(filename)
    # code = extract_annotation(data, "do:")
    code = runcode.extract_do_block(data)
    run_block(code)
    
def times(filename):
    filename = clean_name(filename)
    data = utils.INCLUDED_FILES.get(filename)
    _, code = runcode.extract_times_block(data)
    run_thread_block(code)

def end(filename):
    filename = clean_name(filename)
    data = utils.INCLUDED_FILES.get(filename)
    code = runcode.extract_end_block(data)
    run_block(code)
    
def clean_name(file_name):
    name = file_name[1:-1]
    name.strip()
    return name