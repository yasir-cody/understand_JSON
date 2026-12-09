import requests
import json




# payload = {
#     'message': 'Hello from Python!'
# }

# send = requests.post(
#     'https://httpbin.org/post',
#     json=payload
# )

# response = send.json()

# print(response)







# python_data = {
#     'model' : 'GPT',
#     'prompt' : 'Explain artificial intelligence',
#     'temperature' : 0.7,
#     'active' : True
# }

# change_data = json.dumps(python_data)

# print(change_data)







json_data = '{"model": "GPT", "prompt": "Explain machine learning", "active": true}'

change_data = json.loads(json_data)

print(change_data)
