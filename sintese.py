import numpy as np

def fm_synth(f_port, f_mod, env_port, env_mod, duracao, f_amostragem):
    N = int(duracao * f_amostragem)
    t = np.linspace(0, duracao, N, endpoint=False)

    modulador = np.sin(2 * np.pi * f_mod * t)
    sinal_modulacao = env_mod * modulador
    portadora = np.sin(2 * np.pi * f_port * t + sinal_modulacao)
    sinal_final = env_port * portadora

    return sinal_final