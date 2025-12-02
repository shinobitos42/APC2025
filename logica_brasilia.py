import random

# --- LISTA DE EVENTOS (Tecnologia x Meio Ambiente) ---
EVENTOS = [
    {
        "titulo": "DATACENTER NO LAGO",
        "texto": "Uma Big Tech propõe instalar um datacenter subaquático no Lago Paranoá para economizar refrigeração. Especialistas alertam sobre o aquecimento da água afetar a fauna.",
        "sim": { "pop": 0, "eco": 30, "meio": -30, "tec": 25, "msg": "Servidores resfriados, mas peixes mortos boiam no lago." },
        "nao": { "pop": 0, "eco": -10, "meio": 15, "tec": -10, "msg": "O lago foi salvo, mas a empresa levou o investimento para São Paulo." }
    },
    {
        "titulo": "IA NO JUDICIÁRIO",
        "texto": "Startups sugerem usar Inteligência Artificial para julgar pequenas causas no TJDFT, acelerando processos em 500%, mas sem empatia humana.",
        "sim": { "pop": -15, "eco": 20, "meio": 0, "tec": 30, "msg": "A fila andou! Mas cidadãos reclamam de sentenças robóticas injustas." },
        "nao": { "pop": 10, "eco": -10, "meio": 0, "tec": -15, "msg": "A justiça continua humana, porém lenta e burocrática." }
    },
    {
        "titulo": "MINERAÇÃO NO SOL NASCENTE",
        "texto": "Galpões clandestinos no Sol Nascente usam 'gatos' de energia para minerar Bitcoin. Legalizar e taxar ou fechar tudo?",
        "sim": { "pop": 5, "eco": 25, "meio": -20, "tec": 10, "msg": "Arrecadação subiu, mas a rede elétrica da cidade está instável." },
        "nao": { "pop": -5, "eco": -10, "meio": 10, "tec": -5, "msg": "Galpões fechados. A energia estabilizou, mas perdemos receita digital." }
    },
    {
        "titulo": "LIXO ELETRÔNICO",
        "texto": "Montanhas de placas-mãe velhas acumulam-se no Lixão da Estrutural. Uma empresa quer incinerar tudo para recuperar ouro, liberando fumaça tóxica.",
        "sim": { "pop": -20, "eco": 30, "meio": -35, "tec": 10, "msg": "Recuperamos metais preciosos, mas a qualidade do ar despencou." },
        "nao": { "pop": 10, "eco": -10, "meio": 5, "tec": 0, "msg": "O ar segue limpo, mas o lixo eletrônico continua contaminando o solo." }
    },
    {
        "titulo": "5G NO PARQUE NACIONAL",
        "texto": "Operadoras querem instalar antenas 5G camufladas dentro da reserva ecológica para cobrir áreas de sombra. Biólogos temem pela radiação na fauna.",
        "sim": { "pop": 10, "eco": 15, "meio": -20, "tec": 25, "msg": "Internet ultrarrápida na trilha! Mas pássaros migratórios sumiram." },
        "nao": { "pop": -5, "eco": -5, "meio": 15, "tec": -10, "msg": "A reserva segue intocada. O sinal de celular continua péssimo." }
    },
    {
        "titulo": "HACKATHON CÍVICO",
        "texto": "A UnB propõe um evento de 72h para hackers criarem soluções para o governo. Custo alto com infraestrutura e prêmios.",
        "sim": { "pop": 5, "eco": -10, "meio": 0, "tec": 25, "msg": "Surgiram apps incríveis para o cidadão! O dinheiro foi bem gasto." },
        "nao": { "pop": 0, "eco": 5, "meio": 0, "tec": -15, "msg": "Economizamos verba, mas continuamos usando sistemas dos anos 90." }
    },
    {
        "titulo": "CÂMERAS NOS ÔNIBUS",
        "texto": "Instalar IA que detecta cansaço em motoristas e superlotação em tempo real. O sindicato diz que é vigilância excessiva.",
        "sim": { "pop": 10, "eco": -15, "meio": 0, "tec": 20, "msg": "Acidentes diminuíram! Motoristas se sentem vigiados e estressados." },
        "nao": { "pop": -10, "eco": 5, "meio": 0, "tec": -10, "msg": "Privacidade mantida, mas a ineficiência e acidentes continuam." }
    },
    {
        "titulo": "GOVERNO SEM PAPEL",
        "texto": "Decreto para digitalizar 100% dos documentos do GDF. Exige demitir arquivistas e comprar servidores caros.",
        "sim": { "pop": -10, "eco": 10, "meio": 20, "tec": 30, "msg": "Fim da burocracia física! O desemprego no setor administrativo subiu." },
        "nao": { "pop": 5, "eco": -10, "meio": -15, "tec": -20, "msg": "Mantivemos os empregos, mas toneladas de papel são gastas diariamente." }
    },
    {
        "titulo": "DRONES DE ENTREGA",
        "texto": "Empresa logística quer testar enxame de drones para entregas no Plano Piloto. Vai reduzir motos, mas criar poluição sonora e visual.",
        "sim": { "pop": -5, "eco": 20, "meio": -10, "tec": 30, "msg": "Entregas em minutos! O céu de Brasília parece um enxame de abelhas robóticas." },
        "nao": { "pop": 5, "eco": -10, "meio": 5, "tec": -10, "msg": "O céu continua limpo. O trânsito de motoboys continua caótico." }
    },
    {
        "titulo": "BLOCKCHAIN NA TERRACAP",
        "texto": "Usar blockchain para registrar lotes e acabar com a grilagem digitalmente. O sistema é caro e consome muita energia.",
        "sim": { "pop": 10, "eco": 15, "meio": -15, "tec": 35, "msg": "Fim das fraudes imobiliárias! A conta de luz do governo triplicou." },
        "nao": { "pop": -5, "eco": -10, "meio": 10, "tec": -15, "msg": "Economizamos energia, mas a máfia da terra continua falsificando escrituras." }
    },
    {
        "titulo": "ROBÔS NA LIMPEZA",
        "texto": "Substituir garis por robôs autônomos de varrição noturna. Mais eficientes, mas geram desemprego em massa na base da pirâmide.",
        "sim": { "pop": -30, "eco": 20, "meio": 10, "tec": 25, "msg": "Ruas impecáveis ao amanhecer. Protestos de desempregados bloqueiam o Eixão." },
        "nao": { "pop": 20, "eco": -15, "meio": 0, "tec": -10, "msg": "Empregos salvos. A limpeza continua manual e nem sempre eficiente." }
    },
    {
        "titulo": "ATAQUE RANSOMWARE",
        "texto": "Hackers criptografaram dados da Secretaria de Saúde. Exigem Bitcoin para liberar. Pagar ou formatar tudo e perder históricos?",
        "sim": { "pop": 10, "eco": -40, "meio": 0, "tec": 5, "msg": "Pagamos o resgate. Dados recuperados, mas financiamos o crime digital." },
        "nao": { "pop": -25, "eco": 10, "meio": 0, "tec": -20, "msg": "Não negociamos! Históricos médicos perdidos, caos nos hospitais." }
    },
    {
        "titulo": "WI-FI NAS PARADAS",
        "texto": "Instalar Wi-Fi gratuito em todas as paradas de ônibus, financiado por anúncios que coletam dados dos usuários.",
        "sim": { "pop": 15, "eco": 10, "meio": 0, "tec": 15, "msg": "Povo conectado! A privacidade dos dados virou moeda de troca." },
        "nao": { "pop": -10, "eco": 0, "meio": 0, "tec": -5, "msg": "Privacidade protegida. A população continua gastando seus dados móveis." }
    },
    {
        "titulo": "REAL DIGITAL LOCAL",
        "texto": "Criar uma criptomoeda oficial do DF para pagar benefícios sociais, rastreando cada centavo gasto.",
        "sim": { "pop": -10, "eco": 25, "meio": 0, "tec": 30, "msg": "Corrupção no auxílio zerada! Comerciantes sofrem para adaptar os caixas." },
        "nao": { "pop": 5, "eco": -10, "meio": 0, "tec": -10, "msg": "Seguimos com cartões magnéticos. Desvios continuam ocorrendo." }
    },
    {
        "titulo": "ESCOLA DE PROGRAMAÇÃO",
        "texto": "Converter bibliotecas públicas abandonadas em centros de ensino de Python e Robótica para jovens carentes.",
        "sim": { "pop": 20, "eco": 15, "meio": 0, "tec": 20, "msg": "Uma nova geração de programadores nasce na periferia! Custo alto de manutenção." },
        "nao": { "pop": -5, "eco": 5, "meio": 0, "tec": -10, "msg": "Economizamos verba. As bibliotecas continuam fechadas e sem uso." }
    },
    {
        "titulo": "CARROS AUTÔNOMOS",
        "texto": "Permitir testes de táxis sem motorista no Eixo Monumental. Promessa de inovação, risco de acidentes de software.",
        "sim": { "pop": -5, "eco": 20, "meio": 5, "tec": 35, "msg": "Brasília é vitrine tecnológica! Taxistas protestam violentamente." },
        "nao": { "pop": 10, "eco": -10, "meio": 0, "tec": -15, "msg": "Segurança em primeiro lugar. A tecnologia foi testada em outra capital." }
    },
    {
        "titulo": "EXPORTAÇÃO DE LIXO",
        "texto": "Países ricos querem pagar para enviar lixo eletrônico para ser 'reciclado' (armazenado) em galpões no DF.",
        "sim": { "pop": -15, "eco": 35, "meio": -40, "tec": 5, "msg": "Entrou muito dinheiro! Viramos o lixão digital do primeiro mundo." },
        "nao": { "pop": 5, "eco": -20, "meio": 15, "tec": 0, "msg": "Rejeitamos o lixo tóxico. Perdemos receita fácil." }
    },
    {
        "titulo": "SUPERCOMPUTADOR CLIMÁTICO",
        "texto": "Comprar um supercomputador para prever secas com precisão absoluta. Custa o orçamento anual da cultura.",
        "sim": { "pop": -10, "eco": -20, "meio": 25, "tec": 30, "msg": "Previsões exatas salvam lavouras! O setor cultural está falido." },
        "nao": { "pop": 10, "eco": 10, "meio": -15, "tec": -10, "msg": "Cultura salva. A seca nos pegou de surpresa novamente." }
    },
    {
        "titulo": "VOTO PELO CELULAR",
        "texto": "Testar sistema de votação para leis distritais via app blockchain. Aumenta participação, mas exclui idosos digitais.",
        "sim": { "pop": 5, "eco": 0, "meio": 0, "tec": 25, "msg": "Democracia líquida digital! Idosos reclamam que não sabem usar." },
        "nao": { "pop": 0, "eco": 0, "meio": 0, "tec": -5, "msg": "Mantivemos as audiências públicas presenciais. Participação baixa." }
    },
    {
        "titulo": "FIBRA ÓTICA RURAL",
        "texto": "Subsidiar cabeamento de fibra ótica para fazendas isoladas no PAD-DF. Alto custo, retorno social longo.",
        "sim": { "pop": 10, "eco": -15, "meio": 0, "tec": 15, "msg": "O campo está conectado! Produtores usam IoT para economizar água." },
        "nao": { "pop": -5, "eco": 5, "meio": 0, "tec": -5, "msg": "O campo continua desconectado e ineficiente." }
    }
]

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