import numpy as np
import sounddevice as sd

sample_rate = 44100
bpm = 120
seminima = 60/bpm # 0.5 segundos
colcheia = seminima/2

def calcular_frequencia(n):
    frequencia = 440.0 * (2 ** (n / 12))
    return frequencia

def gerar_ruido(duration):
    amostras = int(sample_rate * duration)
    wave = np.random.uniform(-1, 1, amostras)
    fade_out = np.linspace(1, 0, amostras, endpoint=False)
    return wave * fade_out

def gerar_bumbo(duration):
    amostras = int(sample_rate * duration)
    freqs = np.linspace(150, 20, amostras)

    # calculando o caminho da onda no tempo
    fase = np.cumsum(freqs) / sample_rate
    wave = np.sin(2 * np.pi * fase)
    fade_out = np.linspace(1, 0, amostras, endpoint=False)
    return wave * 0.2 * fade_out 

# transformando a matemática numa ferramenta reutilizável
def gerar_nota(freq, duration):
    # um tracker precisa de silêncio também!
    if freq == 0:
        return np.zeros(int(sample_rate * duration))
        
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    wave = np.sign(np.sin(2 * np.pi * freq * t))
    fade_out = np.linspace(1, 0, int(sample_rate * duration), endpoint=False)
    
    return wave * fade_out # devolve o array já com o volume ajustado

# nossa timeline da música! cada linha é (nome_da_nota, tempo)
partitura = [
    ("a4", seminima),
    ("a3", colcheia),
    ("c4", seminima),
    ("pausa", colcheia),
    ("a4", seminima)
]

# os saltos matemáticos da escala maior de Lá
escala_maior = [0, 2, 4, 5, 7, 9, 11, 12]

# gerando os bloquinhos de áudio das suas notas (2, 7 e 5)
nota_re = gerar_nota(calcular_frequencia(2), colcheia)
nota_mi = gerar_nota(calcular_frequencia(7), colcheia)
nota_fa = gerar_nota(calcular_frequencia(5), colcheia)

# gerando as peças da bateria
caixa = gerar_ruido(seminima)
bumbo = gerar_bumbo(seminima)

# montando os loops! agora a melodia tá cheia de áudio de verdade
loop_bateria = [bumbo, caixa, bumbo, caixa]
loop_melodia = [nota_re, nota_re, nota_mi, nota_fa, nota_mi, nota_mi, nota_fa, nota_fa]

# multiplicando por 2 e costurando as tripas
trilha_bateria = np.concatenate(loop_bateria * 2)
trilha_melodia = np.concatenate(loop_melodia * 2)

# mixagem final
musica_final = (trilha_melodia + trilha_bateria) / 2

sd.play(musica_final, sample_rate)
sd.wait()