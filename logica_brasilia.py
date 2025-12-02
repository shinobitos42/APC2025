import random
import json
import os

# --- CARREGAMENTO DE EVENTOS EXTERNOS ---
NOME_ARQUIVO = "eventos_500_narrativos.json"

def carregar_eventos_json():
    # Verifica se o arquivo existe antes de tentar abrir
    if not os.path.exists(NOME_ARQUIVO):
        print(f"ALERTA: O arquivo '{NOME_ARQUIVO}' não foi encontrado na pasta.")
        print("O jogo vai rodar com um evento de teste para não fechar.")
        return [{
            "titulo": "ARQUIVO NÃO ENCONTRADO",
            "texto": f"O sistema não achou o arquivo {NOME_ARQUIVO}. Coloque-o na mesma pasta do código.",
            "sim": {"pop": 0, "eco": 0, "meio": 0, "tec": 0, "msg": "Verifique a pasta."},
            "nao": {"pop": 0, "eco": 0, "meio": 0, "tec": 0, "msg": "Verifique a pasta."}
        }]

    try:
        # Abre o arquivo com encoding utf-8 para aceitar acentos
        with open(NOME_ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
            print(f"Sucesso! {len(dados)} eventos carregados.")
            return dados
    except Exception as e:
        print(f"ERRO AO LER O JSON: {e}")
        return []

# Carrega a lista para a memória global
EVENTOS = carregar_eventos_json()

# --- CLASSE DO JOGO ---
class Jogo:
    def __init__(self):
        self.reiniciar()

    def reiniciar(self):
        # Stats iniciais
        self.stats = {
            'pop': 50,
            'eco': 50,
            'meio': 50,
            'tec': 50
        }
        
        self.historico = {'pop': [], 'eco': [], 'meio': [], 'tec': []}
        self.salvar_historico()
        
        self.fim_de_jogo = False
        self.motivo_fim = ""
        self.tipo_fim = "" # Guarda se foi 'vitoria' ou 'derrota'

    def salvar_historico(self):
        self.historico['pop'].append(self.stats['pop'])
        self.historico['eco'].append(self.stats['eco'])
        self.historico['meio'].append(self.stats['meio'])
        self.historico['tec'].append(self.stats['tec'])

    def pegar_evento_aleatorio(self):
        if not EVENTOS:
            return {
                "titulo": "ERRO",
                "texto": "Lista de eventos vazia.",
                "sim": {"pop":0,"eco":0,"meio":0,"tec":0,"msg":"Erro"}, 
                "nao": {"pop":0,"eco":0,"meio":0,"tec":0,"msg":"Erro"}
            }
        return random.choice(EVENTOS)

    def verificar_game_over(self):
        # --- CONDICIONAIS DE DERROTA (<= 0) ---
        if self.stats['pop'] <= 0:
            return True, "DERROTA: Revolta Civil! A população invadiu o palácio.", "derrota"
        if self.stats['eco'] <= 0:
            return True, "DERROTA: Falência Múltipla! O DF não tem dinheiro nem para canetas.", "derrota"
        if self.stats['meio'] <= 0:
            return True, "DERROTA: Deserto Tóxico! A cidade tornou-se inabitável.", "derrota"
        if self.stats['tec'] <= 0:
            return True, "DERROTA: Idade das Trevas! Toda a infraestrutura colapsou.", "derrota"
            
        # --- CONDICIONAIS DE VITÓRIA (>= 100) ---
        if self.stats['pop'] >= 100:
            return True, "VITÓRIA: Utopia Social! Nunca houve um povo tão feliz na história.", "vitoria"
        if self.stats['eco'] >= 100:
            return True, "VITÓRIA: Potência Econômica! Brasília virou a Dubai brasileira.", "vitoria"
        if self.stats['meio'] >= 100:
            return True, "VITÓRIA: Paraíso Ecológico! A natureza e a cidade vivem em simbiose perfeita.", "vitoria"
        if self.stats['tec'] >= 100:
            return True, "VITÓRIA: Singularidade! O DF atingiu um nível tecnológico futurista.", "vitoria"
        
        return False, "", ""

    def processar_escolha(self, evento, escolha):
        efeitos = evento[escolha]
        
        # Atualiza os valores
        self.stats['pop'] += efeitos['pop']
        self.stats['eco'] += efeitos['eco']
        self.stats['meio'] += efeitos['meio']
        self.stats['tec'] += efeitos['tec']

        # Garante que fique entre 0 e 100
        for chave in self.stats:
            self.stats[chave] = max(0, min(100, self.stats[chave]))

        self.salvar_historico()
        
        # Verifica Game Over (Vitória ou Derrota)
        fim, motivo, tipo = self.verificar_game_over()
        self.fim_de_jogo = fim
        self.motivo_fim = motivo
        self.tipo_fim = tipo
        
        return efeitos['msg']