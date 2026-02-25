import ollama 

response = ollama. list()
#print(response)
res = ollama.chat(
    model="llama3.2", messages=[{"role": "user", "content": "Why is the sky blue?"}]
)
#print(res.message.content) #res["message"]["content"]

result = ollama.chat(model="llama3.2", messages=[{"role": "user", "content": "Why is the ocean so salty?"}], stream=True,)
#for chunk in result:    
    #print(chunk["message"]["content"], end="", flush=True)

resp = ollama.generate(model="llama3.2", prompt="Write a poem about the sea.", )

#show
#print(ollama.show("llama3.2"))

#create a new model with modelfile
modelfile = """
FROM llama3.2
SYSTEM You are a very smart assistant who knows everything about oceans.
PARAMETER temperature 0.1
"""

ollama.create(
    model="knowitall",
    from_="llama3.2",  # base model
    system="You are a very smart assistant who knows everything about oceans.",
    parameters={"temperature": 0.1},
)
respo = ollama.generate(model="knowitall", prompt="Why is the ocean so salty?")
#print(respo["response"])
ollama.delete("knowitall")