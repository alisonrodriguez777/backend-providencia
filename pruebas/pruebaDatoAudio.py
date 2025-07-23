import wave

wf = wave.open("pruebastt.wav", "rb")
print("Canales:", wf.getnchannels())
print("Frecuencia de muestreo:", wf.getframerate())
print("Bits por muestra:", wf.getsampwidth() * 8)
