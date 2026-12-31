import torch, soundfile as sf, time
torch.set_num_threads(3)
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16)
t="Hola, soy Pípe. Tal vez todavía no me conozcas, pero tengo muchísimas historias que quiero contarte. ¡Esto apenas comienza!"
A="Voz masculina joven, de un muchacho de veinte años, tierna, dulce y cálida, suave y un poco tímida, con una sonrisa. Timbre claro y liviano de tenor. Acento colombiano neutro natural. Habla espontánea y cercana, como contándole algo bonito a un amigo, con pausas naturales e ilusión. No es un niño, no suena infantil ni aguda; tampoco es narrador, locutor ni robot."
B="Voz de un personaje animado adolescente mayor, chico de dieciocho años, amable, soñador y tierno. Tono medio, suave, con aire y calidez. Acento colombiano neutro. Conversación íntima y natural, sin exagerar, con ilusión sincera. No infantil, no aguda, no locutor."
for n,i,sd in (('A',A,3),('B',B,3),('A',A,19),('B',B,19)):
    z=time.time(); torch.manual_seed(sd); w,sr=m.generate_voice_design(text=t,language="Spanish",instruct=i); sf.write(f'j{n}{sd}.wav',w[0],sr); print(n,sd,'dur',round(len(w[0])/sr,2),'took',round(time.time()-z),flush=True)
print('LISTO')
