import asyncio
import websockets
import wave
import sys
import json
async def test_audio():
    uri = "ws://localhost:8000/ws/voz"
    wf = wave.open("pruebastt.wav", "rb")
    final_transcription = []
    try:
        print("✅ Archivo de audio válido. Conectando al WebSockelt...")
        async with websockets.connect(uri) as websocket:
            print("✅ Conectado al WebSocket. Enviando audio...")
            chunk_size = 4000
            total_frames = 0
            while True:
                data = wf.readframes(chunk_size // wf.getsampwidth())
                if len(data) == 0:
                    print("📤 Envío de audio completado")
                    break
                await websocket.send(data)
                total_frames += len(data)
                try:
                    response = await asyncio.wait_for(websocket.recv(), timeout=0.5)
                    response_data = json.loads(response)
                    if response_data.get('final', False):
                        final_text = response_data['text'].strip()
                        final_transcription.append(final_text)
                except asyncio.TimeoutError:
                    continue
                except Exception as e:
                    print(f"❌ Error al recibir respuesta: {e}")
                    break

            # Esperar cualquier resultado final pendiente
            if final_transcription:
                print("\n🔷 Transcripción final completa:")
                print(" ".join(final_transcription))
            else:
                print("⚠️ No se recibió ninguna transcripción final")

            print(f"📊 Total de datos enviados: {total_frames} bytes")

    except websockets.exceptions.ConnectionClosedError:
        print("❌ Conexión cerrada por el servidor")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
    finally:
        wf.close()
        print("🏁 Prueba completada")


if __name__ == "__main__":
    # Añadir soporte para argumentos de línea de comandos
    import argparse

    parser = argparse.ArgumentParser(description="Prueba de WebSocket para speech-to-text")
    parser.add_argument("--file", default="audio_prueba.wav", help="Archivo WAV a enviar")
    args = parser.parse_args()

    if args.file != "audio_prueba.wav":
        print(f"🔈 Usando archivo de audio: {args.file}")

    asyncio.run(test_audio())