from utils import CODE_FILES, dbg
import utils
from coderunner import run_block
import os
from coderunner import run_thread_block
from include_file import do_includes, include_files
import threadc
import runcode

def wait(threads_list):
    dbg('[Waiting] for threads to finish...')
    for t in threads_list:
        t.join()
    dbg("[Ends] Threaded Code")

    dbg(f"\n[Running] End code")
    run_block(utils.END_CODE)
    dbg("[Ends] End code")
    do_includes("end:")

    dbg("[Cleaning]")
    for FILE in CODE_FILES:
        dbg("Removing:", FILE)
        os.remove(FILE)
        
        threads_list.clear()

import processcode

def main(paths: str, is_debug):
    with open(paths, "r") as file:
        data_array = file.read().splitlines()

    data = "\n".join(data_array)
    utils.DATA = data
    utils.DATA_ARRAY = data_array
    utils.WAIT = data.endswith('wait')

    processcode.assign_debug(is_debug)
    include_files(data)
    # --- Extract pub_var ---
    processcode.extract_pub_vars_from_module(data_array)
    do_includes("do:")

    # --- Threads and code setup ---
    threads = int(threadc.threads(data))
    utils.NUM_MAX_THREADS = threads
    
    nums, code = runcode.main(data)
    utils.NUM_THREADS = nums
    lines = data.splitlines()
    
    lang = lines[1].strip() if len(lines) > 1 else ''  
    utils.LANG = lang
    
    dbg("[Running] Threaded Code")
    threads_list = run_thread_block(code)
    do_includes("times:")
        
    # --- Wait for threads if needed ---
    if utils.WAIT:
        wait(threads_list)


if __name__ == "__main__":
    main("app.crs", 'off')