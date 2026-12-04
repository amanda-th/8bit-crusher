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
    "e4": 329.63 # mi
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

# nossa timeline da música! cada linha é (nome_da_nota, tempo)
partitura = [
    ("a4", seminima),
    ("a3", colcheia),
    ("c4", seminima),
    ("pausa", colcheia),
    ("a4", seminima)
]

# lista vazia onde vamos guardar os pedaços de áudio gerados
trilha_de_audio = []

# SEU DESAFIO É ESCREVER O FOR AQUI:
# 1. faça um laço 'for' que passe por cada 'nome, tempo' dentro da 'partitura'.
# 2. dentro do for, busque a frequência exata lá no dicionário usando a chave 'nome'.
# 3. chame a gerar_nota(frequencia, tempo).
# 4. use trilha_de_audio.append(resultado) pra ir enfileirando os sons.
for nome, tempo in partitura:
    freq_hz = frequencias[nome]
    resultado = gerar_nota(freq_hz, tempo)
    trilha_de_audio.append(resultado)

# juntando a lista que o for preencheu
melodia = np.concatenate(trilha_de_audio)

sd.play(melodia, sample_rate)
sd.wait()