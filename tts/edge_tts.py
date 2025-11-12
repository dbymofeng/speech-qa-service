import pyttsx3
from typing import Optional

class EdgeTTS:
    def __init__(self):
        try:
            self.engine = pyttsx3.init()
            rate = self.engine.getProperty('rate')
            self.engine.setProperty('rate', int(rate * 0.95))
        except Exception:
            self.engine = None

    def speak(self, text: str, out_path: Optional[str] = None) -> str:
        if out_path is None:
            out_path = 'out.wav'
        try:
            if self.engine:
                self.engine.save_to_file(text, out_path)
                self.engine.runAndWait()
            else:
                with open(out_path, 'wb') as f:
                    f.write(b'RIFF----WAVEfmt ')
                    f.write(text.encode('utf-8')[:256])
            return out_path
        except Exception as e:
            return f'[TTS error] {e}'
