# Ollama Model Invocation

import requests

def query_ollama(prompt, model="llama3"):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt},
        stream=True
    )

    output = ""
    for line in response.iter_lines():
        if line:
            try:
                chunk = line.decode("utf-8")
                json_obj = requests.models.complexjson.loads(chunk)
                output += json_obj.get("response", "")
            except Exception as e:
                print("Skipping malformed chunk:", chunk)

    return output