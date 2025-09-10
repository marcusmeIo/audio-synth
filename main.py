import numpy as np
from instrumentos import fm_sopro, fm_corda, fm_bate
from processador import sintetizar_string
from audio_utils import salvar_wav

FREQ_AMOSTRAGEM = 44100

def instrumentos():
    print("--- INICIANDO TESTES DA PARTE 1: SÍNTESE DE INSTRUMENTOS ---")

    # 1. Teste de Sopro
    print("\nGerando som de sopro...")
    som_sopro = fm_sopro(frequencia=261.63, duracao=2.0, f_amostragem=FREQ_AMOSTRAGEM)
    salvar_wav("som_sopro.wav", som_sopro, FREQ_AMOSTRAGEM)

    # 2. Teste de Corda
    print("Gerando som de corda...")
    som_corda = fm_corda(frequencia=220.00, duracao=2.5, f_amostragem=FREQ_AMOSTRAGEM)
    salvar_wav("som_corda.wav", som_corda, FREQ_AMOSTRAGEM)

    # 3. Teste de Batida
    print("Gerando sons de batida (fechada e aberta)...")
    som_batida_fechada = fm_bate(frequencia=80, duracao=0.3, f_amostragem=FREQ_AMOSTRAGEM)
    salvar_wav("som_batida_fechada.wav", som_batida_fechada, FREQ_AMOSTRAGEM)

    som_batida_aberta = fm_bate(frequencia=600, duracao=0.3, f_amostragem=FREQ_AMOSTRAGEM)
    salvar_wav("som_batida_aberta.wav", som_batida_aberta, FREQ_AMOSTRAGEM)


def gerando_sons_proecssando_string():
    print("\n--- INICIANDO TESTES DA PARTE 2: PROCESSADOR DE STRING ---")

    #Exemplo 1: Ritmo Percussivo metronomo e variando timbre

    string_ritmo_metronomo = "T2, Ip, Cn54F, Cn54f, Cn54f, Cn54f, Cn54F, Cn54f, Cn54f, Cn54f"
    string_ritmo_variando_timbre = "T1, Ip, Cn22F, Cn24f, Cn84F, Cn52f, Cn22f, Cn24F, Cn54F, Cn82F"
    
    print("\nGerando ritmos percussivos...")
    
    som_ritmo = sintetizar_string(string_ritmo_metronomo, FREQ_AMOSTRAGEM)
    salvar_wav("som_ritmo_percussivo_metronomo.wav", som_ritmo, FREQ_AMOSTRAGEM)
    
    som_ritmo = sintetizar_string(string_ritmo_variando_timbre, FREQ_AMOSTRAGEM)
    salvar_wav("som_ritmo_percussivo_variando_timbre.wav", som_ritmo, FREQ_AMOSTRAGEM)

    #Exemplo 2: Melodia "Asa Branca"
    print("Gerando melodia 'Asa Branca' corda e sopro")

    string_asa_branca_corda = "T1, Ic, Cn34f, Dn34f, En32f, Gn32F, Gn32f, En32f, Fn32f, Fn31F"
    string_asa_branca_sopro = "T1, Is, Cn34f, Dn34f, En32f, Gn32F, Gn32f, En32f, Fn32f, Fn31F"
    
    som_asa_branca_corda = sintetizar_string(string_asa_branca_corda, FREQ_AMOSTRAGEM)
    salvar_wav("som_asa_branca_corda.wav", som_asa_branca_corda, FREQ_AMOSTRAGEM)
    

    som_asa_branca_sopro = sintetizar_string(string_asa_branca_sopro, FREQ_AMOSTRAGEM)
    salvar_wav("som_asa_branca_sopro.wav", som_asa_branca_sopro, FREQ_AMOSTRAGEM)


if __name__ == "__main__":
    instrumentos()
    gerando_sons_proecssando_string()
    print(".wavs gerados na pasta do projeto.")
