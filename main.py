import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("key not found")
    
    parser = argparse.ArgumentParser(description="AI_Agent")
    parser.add_argument("user_prompt", type=str, help="Please add a prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = genai.Client(api_key=api_key)
    
    for i in range (20):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=messages, 
                config=types.GenerateContentConfig(tools=[available_functions], 
                                                system_instruction=system_prompt
                                                )
                )
        except Exception as e:
            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print("Prompt tokens: 0")
                print("Response tokens: 0")
            print("\nError:", e)
            return

        if response.usage_metadata is None:
            raise RuntimeError("failed API request")
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_tokens}")
            print(f"Response tokens: {response_tokens}")

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_results = []
        if response.function_calls:
            for function_call in response.function_calls:
                print()
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception
                
                if not function_call_result.parts[0].function_response.response:
                    raise Exception
                
                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))
                

        else:
            print("\n" + response.text)
            return
    
    else:
        print("Error: Agent reached the maximum number of iterations without producing a final response.")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
