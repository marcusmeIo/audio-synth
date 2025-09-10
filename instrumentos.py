import numpy as np
from sintese import fm_synth

def fm_sopro(frequencia, duracao, f_amostragem=44100):
    f_port = frequencia
    f_mod = frequencia
    indice_modulacao_pico = 5.0

    tempo_ataque = 0.1
    tempo_release = 0.2

    N = int(duracao * f_amostragem)
    
    n_ataque = int(tempo_ataque * f_amostragem)
    n_release = int(tempo_release * f_amostragem)
    n_sustain = N - n_ataque - n_release

    if n_sustain < 0:
        n_ataque = int(N * (tempo_ataque / (tempo_ataque + tempo_release)))
        n_release = N - n_ataque
        n_sustain = 0

    ataque = np.linspace(0, 1, n_ataque)
    sustain = np.ones(n_sustain)
    release = np.linspace(1, 0, n_release)

    env_port = np.concatenate((ataque, sustain, release))
    env_mod = indice_modulacao_pico * env_port

    som_sopro = fm_synth(f_port, f_mod, env_port, env_mod, duracao, f_amostragem)
    
    return som_sopro

def fm_corda(frequencia, duracao, f_amostragem=44100):
    f_port = frequencia
    f_mod = frequencia

    indice_modulacao_pico = 10.0

    decaimento_portadora = 5.0
    decaimento_modulante = 9.0

    N = int(duracao * f_amostragem)
    t = np.linspace(0, duracao, N, endpoint=False)

    env_port = np.exp(-decaimento_portadora * t / duracao)

    env_mod = indice_modulacao_pico * np.exp(-decaimento_modulante * t / duracao)

    som_corda = fm_synth(f_port, f_mod, env_port, env_mod, duracao, f_amostragem)

    return som_corda

def fm_bate(frequencia, duracao, f_amostragem=44100):
    f_port = frequencia
    f_mod = frequencia * 1.414 

    indice_modulacao_pico = 15.0

    decaimento_portadora = 15.0
    decaimento_modulante = 25.0

    N = int(duracao * f_amostragem)
    t = np.linspace(0, duracao, N, endpoint=False)

    env_port = np.exp(-decaimento_portadora * t / duracao)
    env_mod = indice_modulacao_pico * np.exp(-decaimento_modulante * t / duracao)

    som_batida = fm_synth(f_port, f_mod, env_port, env_mod, duracao, f_amostragem)

    return som_batida
