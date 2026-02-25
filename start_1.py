import requests
import json

url = "http://localhost:11434/api/generate"

data = {
    "model": "llama3.2",
    "prompt": "tell me a joke about computers."
}

response = requests.post(url, json=data, stream=True)

#Check  the response status
if response.status_code == 200:
    print("Generated text:", end=" ", flush=True),
    for line in response.iter_lines():
        
        if line:
            #decode the line and parse the json
            decoded_line = line.decode("utf-8")
            try:
                result = json.loads(decoded_line)
            except json.JSONDecodeError:
                continue # skip lines that are not valid JSON
            
            generated_text = result.get("response", "")
            if generated_text:
                print(generated_text, end=" ", flush=True)
    print("\n--- done ---") 
else:
    print(f"Error: {response.status_code} - {response.text}")

        