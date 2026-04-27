class OpenAIClient:
    def __init__(self, api_key):
        self.key = api_key
        self.base_url = "https://api.openai.com"
    
    def generate_response(self, prompt):
         # All logic encapsulated here
        response = f"Response from openAI for the prmpt: {prompt}"
        return response