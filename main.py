import argparse
import os
import sys

#local dependencies
from call_function import available_functions, call_function

from dotenv import load_dotenv
from openai import OpenAI

from prompts import *

def main() -> None:
    parser = argparse.ArgumentParser(description="AI Code Assistant")
    parser.add_argument("user_prompt", type=str, help="Prompt to send to the LLM")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY environment variable not set")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.user_prompt},
    ]
    print("User prompt:", args.user_prompt)
    for _ in range(20):
        content = generate_content(client, messages, args)
        if content is not None:
             break
    else:
        sys.exit(1)
        

    
def generate_content(client: OpenAI, messages: list, args) -> None:
    response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
    )
    if not response.usage:
        raise RuntimeError("API response appears to be malformed")
    
    if args.verbose:
        
        print("Prompt tokens:", response.usage.prompt_tokens)
        print("Response tokens:", response.usage.completion_tokens)

    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, args.verbose)
            messages.append(result_message)
            if result_message["content"] =="":
                    raise Exception("content is empty")
            if args.verbose:
                    print(f"-> {result_message['content']}")
    else:
        print("Response:")
        print(message.content)
        return message.content
    
    

if __name__ == "__main__":
    main()
