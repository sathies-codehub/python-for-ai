class APIconfig:
    version = "1.0"              # Same for all clients
    max_retries = 3              # Same for all clients
    def __init__(self, api_key, model ='gpt-3.5-turbo', max_tokens = 100):
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
    

dev_api_config =  APIconfig(api_key = "dev_api_key", max_tokens=50)
prod_api_config = APIconfig("dev_api_key", "gpt-4", 1000)

print(dev_api_config.model)
print(prod_api_config.model)
print(dev_api_config.max_tokens)
print(prod_api_config.max_tokens)
print(dev_api_config.max_retries)
print(prod_api_config.max_retries)