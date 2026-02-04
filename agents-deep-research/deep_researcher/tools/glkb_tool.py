import os
import sys

# Get the absolute path of the current file
current_file_path = os.path.abspath(__file__)

# Get the directory containing the current file
current_dir = os.path.dirname(current_file_path)

# Get the parent directory (i.e., project_root)
project_root = os.path.dirname(current_dir)

# Add the project_root to sys.path
if project_root not in sys.path:
    sys.path.insert(0, project_root)




from glkb.ai_assistant import chat_one_round
from glkb.ai_assistant import chat_test

@tool
def glkb_tool(input_data: str) -> str:
    
    chat_test()
    exit(1)
    # messages_history = []
    # messages, response = chat_one_round(messages_history, input_data)
    # return response