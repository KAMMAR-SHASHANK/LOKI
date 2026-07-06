import requests
import time

payload= {
  "model": "qwen2.5:3b",
  "prompt": "Say hello World in a sentence",
  "stream":False
}
start=time.time()
r=requests.post("http://localhost:11434/api/generate",json=payload)
end=time.time()
latency=end-start
print(r.status_code)
print(r.json()['response'])
print(latency)
