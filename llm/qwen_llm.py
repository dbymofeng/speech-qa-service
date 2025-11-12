import os, requests
from typing import Optional

class QwenLLM:
    def __init__(self, api_url: Optional[str] = None, api_key: Optional[str] = None):
        self.api_url = api_url or os.environ.get('QWEN_API_URL')
        self.api_key = api_key or os.environ.get('QWEN_API_KEY')

    def ask(self, prompt: str) -> str:
        if not prompt:
            return ''
        if not self.api_url or not self.api_key:
            return f'（LLM stub）自动回答: {prompt}'
        headers = {'Authorization': f'Bearer {self.api_key}', 'Content-Type': 'application/json'}
        payload = {
            'model': 'qwen-v1',
            'input': {'messages': [{'role':'user','content': prompt}]},
            'temperature': 0.2,
            'max_tokens': 512
        }
        try:
            r = requests.post(self.api_url, json=payload, headers=headers, timeout=30)
            r.raise_for_status()
            data = r.json()
            if isinstance(data, dict):
                if 'output' in data and isinstance(data['output'], dict) and 'text' in data['output']:
                    return data['output']['text']
                if 'choices' in data and isinstance(data['choices'], list) and data['choices']:
                    ch = data['choices'][0]
                    if isinstance(ch.get('message'), dict):
                        return ch['message'].get('content','').strip()
                    if 'text' in ch:
                        return ch.get('text','').strip()
            return str(data)
        except Exception as e:
            return f'[LLM error] {e}'
