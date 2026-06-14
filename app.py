API_KEY = 'sk_fake_abc123'
print("App running with key:", API_KEY)
import os
API_KEY = os.environ.get('API_KEY')
print("App running with key:", API_KEY)
