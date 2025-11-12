import argparse, os, tempfile, logging
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse, FileResponse
import uvicorn
from utils.env_config import settings
from asr.openai_asr import OpenAIASR
from llm.qwen_llm import QwenLLM
from tts.edge_tts import EdgeTTS
from utils.logger import get_logger

logger = get_logger('providers_core')

app = FastAPI(title='providers_core - Speech QA')

# instantiate providers
asr = OpenAIASR(model_name=settings.WHISPER_MODEL)
llm = QwenLLM(api_url=settings.QWEN_API_URL, api_key=settings.QWEN_API_KEY)
tts = EdgeTTS()

def pipeline(wav_path: str, out_path: str | None = None):
    text = asr.transcribe(wav_path)
    answer = llm.ask(text)
    audio = tts.speak(answer, out_path=out_path)
    return {'text': text, 'answer': answer, 'audio': audio}

@app.post('/speech_qa')
async def speech_qa(file: UploadFile = File(None), text: str = None):
    if file is None and not text:
        raise HTTPException(status_code=400, detail='either file or text is required')
    if file:
        if not file.filename.lower().endswith(('.wav', '.mp3', '.m4a', '.flac')):
            raise HTTPException(status_code=400, detail='unsupported file type')
        tmp = Path(tempfile.mktemp(suffix=Path(file.filename).suffix))
        data = await file.read()
        tmp.write_bytes(data)
        try:
            res = pipeline(str(tmp))
        finally:
            try:
                tmp.unlink()
            except Exception:
                pass
    else:
        res = {'text': text, 'answer': llm.ask(text), 'audio': tts.speak(llm.ask(text))}
    return JSONResponse(res)

@app.get('/audio')
def get_audio(path: str):
    p = Path(path)
    if not p.exists():
        raise HTTPException(status_code=404, detail='file not found')
    return FileResponse(str(p), media_type='audio/wav', filename=p.name)

@app.get('/healthz')
def healthz():
    return {'ok': True}

def cli_main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', '-i', type=str, help='input audio file (wav)')
    parser.add_argument('--out', '-o', type=str, default='out.wav', help='tts output file')
    args = parser.parse_args()
    if not args.input:
        raise SystemExit('please provide --input <audio file> for CLI mode')
    res = pipeline(args.input, out_path=args.out)
    print('ASR text:', res['text'])
    print('LLM answer:', res['answer'])
    print('TTS output:', res['audio'])

if __name__ == '__main__':
    cli_main()
