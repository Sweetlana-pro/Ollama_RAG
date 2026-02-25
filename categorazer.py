import ollama
import os

model = "llama3.2"

#Paths to import and output files
input_file = "./data/grocery_list.txt"
output_file = "./data/categorized_grocery_list.txt"

#check if the input file exists
if not os.path.exists(input_file):
    print(f"Input file {input_file} does not exist.")
    exit(1)

#Read the uncategorized grocery  items from the input file
with open(input_file, "r") as f:
    grocery_items = f.read().strip()
#Prompt for the model
prompt = f"""
You are a helpful assistant that categorizes and sorts grocery items.
Here is a list of grocery items:
{grocery_items}
Please 
1. Categorize these items into the following categories: Produce, Dairy, Meat, Bakery, Beverages, Snacks, Household Items, etc.
2. Sort the items within each category alphabetically.
3. Present the categorized list in a clear and orgonized manner using bullet points or numbering.
"""

#SEnd the prompt to get the response
try:
    response = ollama.chat(model=model, messages=[{"role": "user", "content": prompt}])
    generated_text = response["message"]["content"]
    
    print("==== Categorized List: ====\n")
    print(generated_text)
    #Write the categorized list to the output file
    with open(output_file, "w") as f:
        f.write(generated_text.strip())
    print(f"Categorized grocery list written to {output_file}.")
except Exception as e:
    print("An error occurred:", str(e))