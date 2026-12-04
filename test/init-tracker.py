import numpy as np
import sounddevice as sd

# configs básicas
sample_rate = 44100
duration = 0.5  # meio segundo
freq = 440.0    # frequência da nota lá

# criando a linha do tempo (array com os instantes do som)
t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

# gerando a onda quadrada com numpy (se o seno for > 0 vira 1, senão -1)
wave = np.sign(np.sin(2 * np.pi * freq * t))

# abaixando o volume pra 10% pra não estourar seu tímpano
audio = wave * 0.1

print(wave[:20])

# mandando pro fone
sd.play(audio, sample_rate)
sd.wait()
