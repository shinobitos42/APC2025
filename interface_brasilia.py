import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sys
from PIL import Image, ImageDraw, ImageOps

# Importa a lógica
from logica_brasilia import Jogo

# Configuração visual
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.jogo = Jogo() 

        # --- CONFIGURAÇÃO DA JANELA ---
        self.title("Governo de Brasília Simulator")
        self.state("zoomed") # Tela Cheia
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # --- CABEÇALHO ---
        self.header = ctk.CTkFrame(self, height=60, corner_radius=0, fg_color="#1a1a1a")
        self.header.grid(row=0, column=0, sticky="ew")
        
        # Título do App
        ctk.CTkLabel(self.header, text="SIMULADOR DF 2077", font=("Roboto Medium", 24), text_color="#3B8ED0").pack(side="left", padx=30, pady=10)
        
        # Semana
        self.lbl_semana = ctk.CTkLabel(self.header, text="SEMANA 1", font=("Roboto", 16, "bold"), text_color="#AAAAAA")
        self.lbl_semana.pack(side="right", padx=30)

        # Container Principal
        self.main_frame = ctk.CTkFrame(self, fg_color="#121212") # Fundo bem escuro
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        
        self.criar_tela_menu()
        self.criar_tela_jogo()
        self.criar_tela_game_over()
        self.mostrar_menu()

    # --- FUNÇÃO AUXILIAR PARA CRIAR ÍCONE CIRCULAR COM BORDA ---
    def criar_imagem_circular(self, imagem_path, tamanho=(100, 100), cor_borda="#3B8ED0", espessura_borda=3):
        try:
            img = Image.open(imagem_path).convert("RGBA")
            
            # Corta quadrado
            width, height = img.size
            min_dim = min(width, height)
            left = (width - min_dim)/2
            top = (height - min_dim)/2
            right = (width + min_dim)/2
            bottom = (height + min_dim)/2
            img = img.crop((left, top, right, bottom))
            img = img.resize(tamanho, Image.LANCZOS)

            # Cria máscara circular
            mask = Image.new('L', tamanho, 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0) + tamanho, fill=255)

            # Aplica máscara
            output = ImageOps.fit(img, mask.size, centering=(0.5, 0.5))
            output.putalpha(mask)

            # Desenha a borda
            draw_img = ImageDraw.Draw(output)
            draw_img.ellipse((0, 0, tamanho[0]-1, tamanho[1]-1), outline=cor_borda, width=espessura_borda)

            return ctk.CTkImage(light_image=output, dark_image=output, size=tamanho)
        except Exception as e:
            print(f"Erro imagem: {e}")
            return None

    # ------------------------------------------------------------------
    # 1. TELA DE MENU
    # ------------------------------------------------------------------
    def criar_tela_menu(self):
        self.tela_menu = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        
        ctk.CTkLabel(self.tela_menu, text="BRASÍLIA", font=("Impact", 90), text_color="#3B8ED0").pack(pady=(120, 0))
        ctk.CTkLabel(self.tela_menu, text="SIMULATOR 2077", font=("Arial", 40, "bold"), text_color="white").pack(pady=(0, 60))
        
        btn_style = {"width": 300, "height": 60, "corner_radius": 30, "font": ("Arial", 18, "bold")}
        
        ctk.CTkButton(self.tela_menu, text="INICIAR MANDATO", fg_color="#2CC985", hover_color="#25A86E", **btn_style, command=self.iniciar_jogo_do_menu).pack(pady=20)
        ctk.CTkButton(self.tela_menu, text="SAIR DO GOVERNO", fg_color="#C92C2C", hover_color="#A82525", **btn_style, command=self.fechar_jogo).pack(pady=20)

    # ------------------------------------------------------------------
    # 2. TELA DO JOGO (LAYOUT ESTILO MOBA/LOL)
    # ------------------------------------------------------------------
    def criar_tela_jogo(self):
        self.tela_jogo = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        
        # --- BARRAS DE STATUS (Topo) ---
        self.frame_barras = ctk.CTkFrame(self.tela_jogo, fg_color="#222222", corner_radius=15)
        self.frame_barras.pack(fill="x", pady=30, padx=100, ipady=10)
        
        self.barras_visuais = {} 
        # Ícones e cores para cada status
        itens = [("👥 População", "pop", "#3498db"), 
                 ("💰 Economia", "eco", "#f1c40f"), 
                 ("🌳 Ambiente", "meio", "#2ecc71"), 
                 ("🤖 Tecnologia", "tec", "#9b59b6")]
        
        for i, (nome, chave, cor) in enumerate(itens):
            frame = ctk.CTkFrame(self.frame_barras, fg_color="transparent")
            frame.pack(side="left", expand=True, padx=20)
            
            ctk.CTkLabel(frame, text=nome, font=("Roboto", 14, "bold"), text_color="#eeeeee").pack(anchor="w")
            
            barra = ctk.CTkProgressBar(frame, width=200, height=12, progress_color=cor, fg_color="#444")
            barra.set(0.5)
            barra.pack(pady=5)
            
            texto_valor = ctk.CTkLabel(frame, text="50%", font=("Roboto", 11), text_color="#bbbbbb")
            texto_valor.pack(anchor="e")
            self.barras_visuais[chave] = (barra, texto_valor)

        # --- CARTÃO DE EVENTO (Centro) ---
        # Um fundo escuro com borda sutil
        self.frame_carta = ctk.CTkFrame(self.tela_jogo, corner_radius=20, fg_color="#1E1E1E", border_width=2, border_color="#333")
        self.frame_carta.pack(expand=True, fill="both", padx=150, pady=(20, 40))

        # --- LAYOUT HORIZONTAL DENTRO DO CARTÃO ---
        # Container que segura a imagem na esquerda e textos na direita
        self.header_carta = ctk.CTkFrame(self.frame_carta, fg_color="transparent")
        self.header_carta.pack(fill="x", padx=40, pady=40)

        # 1. IMAGEM (Esquerda) - Estilo MOBA
        # Tenta carregar imagem, se não tiver, cria um placeholder
        retrato_img = self.criar_imagem_circular("retrato_personagem.png", tamanho=(130, 130))
        if not retrato_img:
            # Placeholder se não tiver imagem
            print("Imagem não encontrada, usando placeholder.")
        
        # Label da Imagem
        self.lbl_retrato = ctk.CTkLabel(self.header_carta, text="", image=retrato_img)
        self.lbl_retrato.pack(side="left", anchor="n") # Alinha no topo esquerdo

        # 2. TEXTOS (Direita da Imagem)
        self.container_texto = ctk.CTkFrame(self.header_carta, fg_color="transparent")
        self.container_texto.pack(side="left", fill="both", expand=True, padx=(30, 0))

        # Título (Manchete)
        self.lbl_titulo = ctk.CTkLabel(self.container_texto, text="TITULO DO EVENTO", 
                                       font=("Roboto", 32, "bold"), text_color="white", 
                                       anchor="w", justify="left")
        self.lbl_titulo.pack(fill="x", pady=(5, 15))
        
        # Descrição (Corpo do texto) - SEM line_spacing
        self.lbl_desc = ctk.CTkLabel(self.container_texto, text="Descrição do evento...", 
                                     font=("Roboto", 18), text_color="#dddddd", 
                                     anchor="w", justify="left", wraplength=700)
        self.lbl_desc.pack(fill="x", anchor="w")

        # --- BOTÕES DE DECISÃO (Fundo do Cartão) ---
        self.frame_botoes = ctk.CTkFrame(self.frame_carta, fg_color="transparent")
        self.frame_botoes.pack(side="bottom", fill="x", pady=40, padx=40)
        
        btn_conf = {"height": 55, "font": ("Roboto", 16, "bold"), "corner_radius": 12}
        
        ctk.CTkButton(self.frame_botoes, text="APROVAR PROPOSTA", fg_color="#27ae60", hover_color="#219150", 
                      command=lambda: self.escolher('sim'), **btn_conf).pack(side="left", expand=True, fill="x", padx=(0, 10))
        
        ctk.CTkButton(self.frame_botoes, text="REJEITAR PROPOSTA", fg_color="#c0392b", hover_color="#a93226", 
                      command=lambda: self.escolher('nao'), **btn_conf).pack(side="right", expand=True, fill="x", padx=(10, 0))

    # ------------------------------------------------------------------
    # 3. TELA DE GAME OVER (COM VITÓRIA VERDE)
    # ------------------------------------------------------------------
    def criar_tela_game_over(self):
        self.tela_fim = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        
        # O texto e cor serão definidos na hora de mostrar a tela
        self.lbl_fim_titulo = ctk.CTkLabel(self.tela_fim, text="FIM DE JOGO", font=("Impact", 60))
        self.lbl_fim_titulo.pack(pady=(50, 10))
        
        self.lbl_fim_motivo = ctk.CTkLabel(self.tela_fim, text="Motivo...", font=("Roboto", 24), text_color="white")
        self.lbl_fim_motivo.pack(pady=10)
        
        self.area_grafico = ctk.CTkFrame(self.tela_fim, fg_color="#222")
        self.area_grafico.pack(expand=True, fill="both", padx=100, pady=30)

        frame_btns = ctk.CTkFrame(self.tela_fim, fg_color="transparent")
        frame_btns.pack(pady=30)

        ctk.CTkButton(frame_btns, text="TENTAR NOVAMENTE", width=200, height=50, fg_color="#3B8ED0", 
                      command=self.resetar_jogo).pack(side="left", padx=10)
        ctk.CTkButton(frame_btns, text="MENU PRINCIPAL", width=200, height=50, fg_color="#555", 
                      command=self.mostrar_menu).pack(side="left", padx=10)

    # --- NAVEGAÇÃO E LÓGICA ---
    def esconder_tudo(self):
        self.tela_menu.pack_forget()
        self.tela_jogo.pack_forget()
        self.tela_fim.pack_forget()

    def mostrar_menu(self):
        self.esconder_tudo()
        self.tela_menu.pack(fill="both", expand=True)

    def iniciar_jogo_do_menu(self):
        self.jogo.reiniciar()
        self.esconder_tudo()
        self.tela_jogo.pack(fill="both", expand=True)
        self.proximo_turno()

    def resetar_jogo(self):
        self.iniciar_jogo_do_menu()

    def mostrar_tela_fim(self):
        self.esconder_tudo()
        self.tela_fim.pack(fill="both", expand=True)
        
        self.lbl_fim_motivo.configure(text=self.jogo.motivo_fim)
        
        # CORRIGE A COR DEPENDENDO SE GANHOU OU PERDEU
        if self.jogo.tipo_fim == "vitoria":
            self.lbl_fim_titulo.configure(text="MANDATO LENDÁRIO!", text_color="#2ecc71") # Verde
        else:
            self.lbl_fim_titulo.configure(text="MANDATO ENCERRADO", text_color="#e74c3c") # Vermelho

        self.gerar_grafico()

    def fechar_jogo(self):
        self.destroy()
        sys.exit()

    def atualizar_barras(self):
        stats = self.jogo.stats
        for chave, valor in stats.items():
            barra, texto = self.barras_visuais[chave]
            barra.set(valor / 100)
            texto.configure(text=f"{int(valor)}%")
            
            # Cores dinâmicas (Fica vermelho se estiver baixo, verde se alto)
            if valor < 20: barra.configure(progress_color="#e74c3c")
            elif valor > 80: barra.configure(progress_color="#2ecc71")
            else:
                cores = {"pop": "#3498db", "eco": "#f1c40f", "meio": "#2ecc71", "tec": "#9b59b6"}
                barra.configure(progress_color=cores[chave])

    def proximo_turno(self):
        if self.jogo.fim_de_jogo:
            self.mostrar_tela_fim()
            return
        semana_atual = len(self.jogo.historico['pop'])
        self.lbl_semana.configure(text=f"SEMANA {semana_atual}")
        
        self.evento_atual = self.jogo.pegar_evento_aleatorio()
        
        # Atualiza textos
        self.lbl_titulo.configure(text=self.evento_atual['titulo'])
        self.lbl_desc.configure(text=self.evento_atual['texto'])
        
        self.atualizar_barras()

    def escolher(self, opcao):
        self.jogo.processar_escolha(self.evento_atual, opcao)
        self.proximo_turno()

    def gerar_grafico(self):
        for widget in self.area_grafico.winfo_children():
            widget.destroy()
            
        # Gráfico escuro
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(8, 4), dpi=100)
        fig.patch.set_facecolor('#222')
        ax.set_facecolor('#222')
        
        hist = self.jogo.historico
        x = range(len(hist['pop']))
        
        ax.plot(x, hist['pop'], label='População', color='#3498db', linewidth=2)
        ax.plot(x, hist['eco'], label='Economia', color='#f1c40f', linewidth=2)
        ax.plot(x, hist['meio'], label='Ambiente', color='#2ecc71', linewidth=2)
        ax.plot(x, hist['tec'], label='Tecnologia', color='#9b59b6', linewidth=2)
        
        ax.legend(facecolor='#333', framealpha=1)
        ax.grid(color='#444', linestyle='--', linewidth=0.5)
        ax.set_title("Desempenho da Gestão", color="white")
        
        # Remove bordas feias do gráfico
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        canvas = FigureCanvasTkAgg(fig, master=self.area_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

if __name__ == "__main__":
    app = App()
    app.mainloop()