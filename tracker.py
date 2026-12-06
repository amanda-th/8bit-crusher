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
    return wave * 0.25 * fade_out 

# transformando a matemática numa ferramenta reutilizável
def gerar_nota(freq, duration):
    # um tracker precisa de silêncio também!
    if freq == 0:
        return np.zeros(int(sample_rate * duration))
        
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    wave = np.sign(np.sin(2 * np.pi * freq * t))
    fade_out = np.linspace(1, 0, int(sample_rate * duration), endpoint=False)
    
    return wave * fade_out * 0.5 # devolve o array já com o volume ajustado

def fabricar_acorde(grau, duration):
    # o grau 1 na verdade é o índice 0 da lista!
    i = grau - 1 
    
    # aplicando a regra musical: pega a nota, pula uma, pega a próxima
    base = escala[i]
    terca = escala[i + 2]
    quinta = escala[i + 4]
    
    # gera o áudio das 3 notas passando pelo cálculo de frequência
    audio_base = gerar_nota(calcular_frequencia(base), duration)
    audio_terca = gerar_nota(calcular_frequencia(terca), duration)
    audio_quinta = gerar_nota(calcular_frequencia(quinta), duration)
    
    # mixa tudo dividindo por 3 pra não dar clipping (estouro)
    return (audio_base + audio_terca + audio_quinta) / 3

def fabricar_baixo(grau, duration):
    # pega o índice igualzinho no acorde
    i = grau - 1 
    
    # pega SÓ a nota base do acorde
    base = escala[i]
    
    # a mágica do grave: subtrai 24 semitons para descer duas oitavas!
    nota_grave = base - 24 
    
    # gera o áudio dessa nota super grave
    return gerar_sawtooth(calcular_frequencia(nota_grave), duration)

def gerar_sawtooth(freq, duration):
    if freq == 0:
        return np.zeros(int(sample_rate * duration))
        
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    
    # a rampa infinita cortada pelo módulo (% 1) que vai de 0 a 1
    fase = (t * freq) % 1
    
    # multiplicamos por 2 e tiramos 1 para a onda centralizar entre -1 e 1
    wave = 2 * fase - 1
    
    # nosso escorregador de volume para não dar o clique no final
    fade_out = np.linspace(1, 0, int(sample_rate * duration), endpoint=False)
    
    return wave * fade_out * 0.35

# os saltos matemáticos da escala maior de Lá
# escala_maior = [0, 2, 4, 5, 7, 9, 11, 12]

# duas oitavas da escala maior para a gente ter espaço para "pular"
escala = [0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19, 21, 23]

# I, V, vi, IV (Graus 1, 5, 6 e 4)
acorde1 = fabricar_acorde(1, seminima)
acorde5 = fabricar_acorde(5, seminima)
acorde6 = fabricar_acorde(6, seminima)
acorde4 = fabricar_acorde(4, seminima)

progressao_pop = np.concatenate([acorde1, acorde5, acorde6, acorde4])

baixo1 = fabricar_baixo(1, seminima)
baixo5 = fabricar_baixo(5, seminima)
baixo6 = fabricar_baixo(6, seminima)
baixo4 = fabricar_baixo(4, seminima)

trilha_baixo = np.concatenate([baixo1, baixo5, baixo6, baixo4])

# 1. gera os instrumentos de percussão (já temos as funções!)
caixa = gerar_ruido(seminima)
bumbo = gerar_bumbo(seminima)

# 2. monta a trilha da bateria com exatamente 4 tempos de semínima
trilha_bateria = np.concatenate([bumbo, caixa, bumbo, caixa])

musica_completa = (progressao_pop + trilha_bateria + trilha_baixo) / 3
# 4. play!
sd.play(musica_completa, sample_rate)
sd.wait()