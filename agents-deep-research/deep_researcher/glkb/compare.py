from cypher_agent import generate_cypher_query, run_cypher
import requests
import json
from ai_assistant import chat_one_round
from _thread import start_new_thread
import time
from multi_thread_workers import map_infinite_retry
import anthropic
from openai import OpenAI
from copy import deepcopy

FILE_PATH = 'final_2000_grok_thinking_less_relationship_20250417_gpt_direct_20250421.json'

MODEL = 'claude-3-7-sonnet-20250219'
API_KEY = ''
OPENAI_API_KEY = ""
GROK_API_KEY = ''
grok_client_openai = OpenAI(api_key=GROK_API_KEY, base_url="https://api.x.ai/v1/")

claude_client = anthropic.Client(api_key=API_KEY)
client = OpenAI(api_key=OPENAI_API_KEY)

PROMPT_DIRECT = '''Please answer the following question.
Please note that:
1. Answer in plain text format, don't use markdown.

Question: $question$'''

PROMPT_GLKB = '''Please answer the following question.
Please note that:
1. Answer in 75 to 100 words.
2. Answer in plain text format, don't use markdown.
3. Answer in one paragraph, with several sentences.
4. Do not include the pubmed id number in your final response.

Question: $question$'''

def answer_one_gpt_direct(item: dict) -> dict:
    question = item['input']["less_relationship"]
    input = PROMPT_DIRECT.replace('$question$', question)
    response = client.chat.completions.create(model='gpt-4o', temperature=0.25, top_p=1.0, max_tokens=500,
                                              messages=[{'role': 'user', 'content': input}])
    answer = response.choices[0].message.content
    item = deepcopy(item)
    item['gpt_direct'] = answer
    return item

def process_question(question: str):
    history, answer = chat_one_round([], question)
    return {'chat_history': history, 'final_answer': answer}

def safe_process_question(question):
    l = []
    start_new_thread(lambda: l.append(process_question(question)), ())
    for i in range(900):
        time.sleep(0.1)
        if len(l) > 0:
            return l[0]
    assert False

def answer_one_glkb_gpt(item: dict):
    question = item['input']["less_relationship"]
    input = PROMPT_DIRECT.replace('$question$', question)
    result = safe_process_question(input)
    pmid = item['input']['pmid']
    history = result['chat_history']
    output = "\n\n".join([message['content'] for message in history])
    if (pmid in output):
        print('$$$found$$$')
    else:
        print('$$$unfound$$$')
    item = deepcopy(item)
    item['glkb_gpt'] = result
    return item

if __name__ == '__main__':
    data = json.loads(open(FILE_PATH).read())[:200]
    results = map_infinite_retry(answer_one_gpt_direct, data, max_workers=50, print_progress=True)
    # results = map_infinite_retry(answer_one_glkb_gpt, data, max_workers=5, print_progress=True)
    print(results)
    open('final_2000_grok_thinking_less_relationship_20250417_gpt_direct_20250421_4.json', 'w').write(json.dumps(results, ensure_ascii=False, indent=2))