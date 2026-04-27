from client import OpenAIClient

client = OpenAIClient("myAPIKey")
response = client.generate_response("Explain Python")
print(response)