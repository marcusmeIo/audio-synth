import numpy as np
from instrumentos import fm_corda, fm_sopro, fm_bate

F_REF = 55.0

SEMITONS_BASE = {
    'A': 0, 'B': 2, 'C': 3, 'D': 5, 'E': 7, 'F': 8, 'G': 10
}

ACIDENTES = {
    'b': -1,
    'n': 0,
    's': 1
}

def calcular_frequencia(nota_str):

    if len(nota_str) < 5:
        raise ValueError(f"A string da nota '{nota_str}' é inválida, deve ter 5 caracteres.")

    nome = nota_str[0].upper()
    acidente = nota_str[1].lower()
    oitava = int(nota_str[2])

    k_base = SEMITONS_BASE[nome]
    k_acidente = ACIDENTES[acidente]
    k_oitava = (oitava - 1) * 12
    k_total = k_base + k_acidente + k_oitava

    frequencia = F_REF * (2**(k_total / 12.0))
    
    return frequencia

def sintetizar_string(string_de_entrada, f_amostragem):
    mapa_instrumentos = {
        'c': fm_corda,
        's': fm_sopro,
        'p': fm_bate
    }

    duracao_padrao = 1.0
    instrumento_atual = fm_sopro

    lista_de_sons = []

    blocos = [bloco.strip() for bloco in string_de_entrada.split(',')]

    for bloco in blocos:
        if not bloco: continue

        comando = bloco[0].upper()

        if comando == 'T':
            duracao_padrao = float(bloco[1:])
        
        elif comando == 'I':
            codigo_instrumento = bloco[1:].lower()
            instrumento_atual = mapa_instrumentos[codigo_instrumento]
        
        else:
            frequencia = calcular_frequencia(bloco)
            intensidade = bloco[4]
            amplitude = 1.0 if intensidade == 'F' else 0.5
            
            divisor_duracao = int(bloco[3])
            
            if divisor_duracao <= 0:
                duracao_nota = duracao_padrao
            else:
                duracao_nota = duracao_padrao / divisor_duracao
            som_nota = instrumento_atual(frequencia=frequencia, duracao=duracao_nota, f_amostragem=f_amostragem)
            
            if som_nota is not None and som_nota.size > 0:
                lista_de_sons.append(som_nota * amplitude)

    som_final = np.concatenate(lista_de_sons) if lista_de_sons else np.array([])
    return som_final
