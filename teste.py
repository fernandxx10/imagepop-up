import tkinter as tk
from PIL import Image, ImageTk
#import time # Embora tkinter.after seja melhor para GUIs, time pode ser útil para calcular o delta inicial

def fade_image_popup(image_path, duration_seconds=3.0, steps=100):
    """
    Exibe uma imagem em tela cheia e faz ela desaparecer gradualmente.

    Args:
        image_path (str): O caminho para o arquivo da imagem.
        duration_seconds (int): A duração total do efeito de fade em segundos.
        steps (int): O número de passos para o fade (quanto maior, mais suave).
    """

    root = tk.Tk()
    root.attributes('-fullscreen', True) # Deixa a janela em tela cheia
    root.attributes('-alpha', 1.0)      # Começa totalmente visível
    root.overrideredirect(True)         # Remove barras de título e bordas
    root.attributes("-topmost", True) # Mantém a janela sempre no topo

    # Obter as dimensões da tela
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    try:
        # Carregar e redimensionar a imagem mantendo a proporção
        img = Image.open(image_path)
        img_width, img_height = img.size

        # Calcular o fator de redimensionamento para caber na tela
        ratio = min(screen_width / img_width, screen_height / img_height)
        new_width = int(img_width * ratio)
        new_height = int(img_height * ratio)

        # Redimensionar a imagem (usando o resampling adequado)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS) # Ou Image.LANCZOS em versões mais antigas

        # Converter a imagem para um formato compatível com Tkinter
        photo_img = ImageTk.PhotoImage(img)

        # Criar um Label para exibir a imagem. Use um Canvas se precisar de mais controle
        # Mas Label com pack(expand=True) e um background pode funcionar
        label = tk.Label(root, image=photo_img, bg='black') # Fundo preto caso a imagem não cubra tudo

        # Centralizar e expandir o label (a imagem ficará centralizada nele)
        label.pack(expand=True, fill='both')

        # Manter uma referência à imagem para evitar que seja coletada pelo garbage collector
        label.image = photo_img

        # --- Lógica do Fade Out ---
        alpha_step = 1.0 / steps
        fade_delay_ms = int((duration_seconds * 1000) / steps) # Delay em milissegundos

        def perform_fade(current_alpha):
            """Função recursiva para diminuir a transparência."""
            if current_alpha > 0:
                new_alpha = max(0.0, current_alpha - alpha_step) # Garante que não fique negativo
                root.attributes('-alpha', new_alpha)
                # Agenda a próxima etapa do fade
                root.after(fade_delay_ms, lambda: perform_fade(new_alpha))
            else:
                # Quando a imagem estiver totalmente transparente, feche a janela
                root.destroy()

        # Inicia o processo de fade após um pequeno delay inicial, se desejar que ela apareça por um instante antes de começar a sumir
        # Caso contrário, chame perform_fade(1.0) imediatamente.
        # Vamos iniciar imediatamente para o efeito "pop up e sumindo"
        perform_fade(0.8)


    except FileNotFoundError:
        print(f"Erro: O arquivo de imagem '{image_path}' não foi encontrado.")
        root.destroy() # Fecha a janela se o arquivo não existir
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        root.destroy() # Fecha a janela em caso de outros erros

    # Inicia o loop principal do Tkinter
    root.mainloop()

# --- Como usar ---
if __name__ == "__main__":
    
    imagem = input()

    match imagem:
        case 'cinema':
            image_path = 'cinema.jpg'
        case 'perdemo':
            image_path = 'perdemo.jpg'
        case 'la ele'|'ele é'|'lá ele':
            image_path = 'laele.jpg'
    
    
    # Substitua 'sua_imagem.png' pelo caminho da sua imagem
    # Substitua 5 pelo número de segundos que você quer que o fade dure
    fade_image_popup(image_path, duration_seconds=2.0, steps=50)
    # Exemplo com outra imagem e duração
    # fade_image_popup('outra_imagem.jpg', duration_seconds=3)