import numpy as np
from scipy.io.wavfile import write as write_wav

def salvar_wav(nome_arquivo, sinal, f_amostragem):
    sinal_normalizado = sinal / np.max(np.abs(sinal))
    
    sinal_int16 = np.int16(sinal_normalizado * 32767)
    
    write_wav(nome_arquivo, f_amostragem, sinal_int16)
    print(f"Áudio salvo em '{nome_arquivo}'")