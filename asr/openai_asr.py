import os
try:
    import whisper
except Exception:
    whisper = None

class OpenAIASR:
    def __init__(self, model_name: str = 'small'):
        self.model_name = model_name or os.environ.get('WHISPER_MODEL', 'small')
        self.model = None
        if whisper is not None:
            try:
                self.model = whisper.load_model(self.model_name)
            except Exception:
                self.model = None

    def transcribe(self, audio_path: str) -> str:
        if self.model:
            try:
                result = self.model.transcribe(audio_path)
                return result.get('text', '').strip()
            except Exception as e:
                return f'[ASR error] {e}'
        return '（ASR stub）这是一个测试语音识别结果'
