import numpy as np
import sounddevice as sd

sample_rate = 44100
bpm = 120
seminima = 60/bpm # 0.5 segundos
colcheia = seminima/2

frequencias = { #hz
    "a4": 440.0, # lá central
    "a3": 220.0, # lá grave
    "c4": 261.32, # dó
    "pausa": 0
}

# transformando a matemática numa ferramenta reutilizável
def gerar_nota(freq, duration):
    # um tracker precisa de silêncio também!
    if freq == 0:
        return np.zeros(int(sample_rate * duration))
        
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    wave = np.sign(np.sin(2 * np.pi * freq * t))
    
    return wave * 0.1 # devolve o array já com o volume ajustado

# fabricando os bloquinhos de áudio (
som1 = gerar_nota(frequencias["a4"], seminima)
som2 = gerar_nota(frequencias["a3"], colcheia)
som3 = gerar_nota(frequencias["c4"], seminima)

# a mágica do numpy: costurando os arrays numa tripa só
melodia = np.concatenate([som1, som2, som3])

# toca a tripa inteira
sd.play(melodia, sample_rate)
sd.wait()