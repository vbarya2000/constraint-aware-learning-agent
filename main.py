import ollama

# User input
user_query = input("Ask something: ")

# Send to local model
response = ollama.chat(
    model='llama3.2',
    messages=[
        {
            'role': 'user',
            'content': user_query,
        }
    ]
)

# Print response
print("\nAI Response:\n")
print(response['message']['content'])