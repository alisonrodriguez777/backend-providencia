
from fastapi import APIRouter, WebSocket
from starlette.websockets import WebSocketDisconnect
from vosk import Model, KaldiRecognizer
import json
import os
router = APIRouter()

# Cargar el modelo de Vosk
model_path = os.path.join(os.path.dirname(__file__), "vosk-model-es-0.42")
model_path = os.path.abspath(model_path)
model = Model(model_path)
@router.websocket("/ws/voz")
async def websocket_voz(websocket: WebSocket):
    await websocket.accept()
    recognizer = KaldiRecognizer(model, 16000)
    try:
        while True:
            data = await websocket.receive_bytes()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                if result.get("text"):
                    await websocket.send_text(json.dumps({
                        "text": result["text"].strip(),
                        "final": True
                    }))
            partial = json.loads(recognizer.PartialResult())
            if partial.get("partial"):
                await websocket.send_text(json.dumps({
                    "partial": partial["partial"].strip(),
                    "final": False
                }))
    except WebSocketDisconnect:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        try:
            await websocket.close()
        except:
            pass