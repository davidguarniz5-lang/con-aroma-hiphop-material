"""La voz de PIPE para videos nuevos.
uso:  python hablar.py "¡Hola! Soy Pípe y hoy les cuento una historia." salida.wav [semilla]
Escribe el nombre como «Pípe», con tilde, para que no lo pronuncie en inglés.
Requiere: pip install qwen-tts soundfile torch   (la primera vez descarga el modelo)"""
import sys, pathlib, torch, soundfile as sf
from qwen_tts import Qwen3TTSModel
REF = pathlib.Path(__file__).resolve().parents[2] / '05_VOZ' / 'voz_de_referencia.wav'
texto, salida = sys.argv[1], sys.argv[2]; torch.manual_seed(int(sys.argv[3]) if len(sys.argv) > 3 else 700)
m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16)
p = m.create_voice_clone_prompt(ref_audio=str(REF), ref_text="Hola, soy Pípe. Tal vez todavía no me conozcas, pero tengo muchísimas historias que quiero contarte. ¡Esto apenas comienza!")
w, sr = m.generate_voice_clone(text=texto.replace('PIPE', 'Pípe').replace('Pipe', 'Pípe'), language="Spanish", voice_clone_prompt=p)
sf.write(salida, w[0], sr); print(salida, round(len(w[0]) / sr, 2), 's')
