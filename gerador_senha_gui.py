import customtkinter as ctk
import random
import string
from tkinter import messagebox

# ---------- Configurações ----------
ctk.set_appearance_mode("light")  # tema inicial
ctk.set_default_color_theme("blue")  # cores modernas

# ---------- Idiomas ----------
TEXTOS = {
    "pt": {
        "titulo": "Gerador de Senhas Moderno",
        "tamanho": "Tamanho:",
        "quantidade": "Quantidade:",
        "maiusculas": "Maiúsculas",
        "numeros": "Números",
        "simbolos": "Símbolos",
        "gerar": "Gerar Senhas",
        "copiar": "Copiar Senha",
        "tema": "Tema:",
        "senha_selecionada": "Senha selecionada:",
        "senhas_geradas": "Senhas geradas:",
        "forca": "Força:",
        "erro_valor": "Digite valores válidos para tamanho e quantidade!",
        "erro_caractere": "Selecione pelo menos um tipo de caractere!",
        "copiado": "Senha copiada para a área de transferência.",
        "atencao": "Atenção",
    },
    "en": {
        "titulo": "Modern Password Generator",
        "tamanho": "Length:",
        "quantidade": "Quantity:",
        "maiusculas": "Uppercase",
        "numeros": "Numbers",
        "simbolos": "Symbols",
        "gerar": "Generate Passwords",
        "copiar": "Copy Password",
        "tema": "Theme:",
        "senha_selecionada": "Selected Password:",
        "senhas_geradas": "Generated Passwords:",
        "forca": "Strength:",
        "erro_valor": "Enter valid values for length and quantity!",
        "erro_caractere": "Select at least one character type!",
        "copiado": "Password copied to clipboard.",
        "atencao": "Attention",
    }
}

idioma_atual = "pt"  # idioma inicial

# ---------- Funções ----------
def calcular_forca(senha):
    if len(senha) < 6:
        return "Fraca", "red"
    score = 0
    if any(c.islower() for c in senha): score += 1
    if any(c.isupper() for c in senha): score += 1
    if any(c.isdigit() for c in senha): score += 1
    if any(c in string.punctuation for c in senha): score += 1
    if len(senha) >= 12: score += 1

    if score <= 2: return "Fraca", "red"
    if score == 3: return "Média", "orange"
    if score == 4: return "Forte", "green"
    return "Muito Forte", "darkgreen"

def gerar_senhas():
    try:
        tamanho = int(entry_tamanho.get())
        quantidade = int(entry_quantidade.get())
        if tamanho <= 0 or quantidade <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(TEXTOS[idioma_atual]["atencao"], TEXTOS[idioma_atual]["erro_valor"])
        return

    caracteres = string.ascii_lowercase
    if var_maiusculas.get(): caracteres += string.ascii_uppercase
    if var_numeros.get(): caracteres += string.digits
    if var_simbolos.get(): caracteres += string.punctuation

    if not caracteres:
        messagebox.showerror(TEXTOS[idioma_atual]["atencao"], TEXTOS[idioma_atual]["erro_caractere"])
        return

    text_senhas.delete("1.0", ctk.END)
    for _ in range(quantidade):
        senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
        forca, _ = calcular_forca(senha)
        text_senhas.insert(ctk.END, f"{senha}  [{forca}]\n")

    atualizar_primeira_senha()

def atualizar_primeira_senha():
    content = text_senhas.get("1.0", "1.end").strip()
    if content:
        primeira = content.split()[0]
        entry_senha.delete(0, ctk.END)
        entry_senha.insert(0, primeira)
        forca, cor = calcular_forca(primeira)
        label_forca.configure(text=f"{TEXTOS[idioma_atual]['forca']} {forca}", text_color=cor)

def copiar_senha():
    content = text_senhas.get("1.0", ctk.END).strip()
    if not content:
        messagebox.showwarning(TEXTOS[idioma_atual]["atencao"], TEXTOS[idioma_atual]["erro_caractere"])
        return
    senha = content.split()[0]
    root.clipboard_clear()
    root.clipboard_append(senha)
    messagebox.showinfo(TEXTOS[idioma_atual]["copiado"], TEXTOS[idioma_atual]["copiado"])

def mudar_tema(choice):
    ctk.set_appearance_mode(choice)

def mudar_idioma(choice):
    global idioma_atual
    idioma_atual = choice
    atualizar_textos()

def atualizar_textos():
    label_titulo.configure(text=TEXTOS[idioma_atual]["titulo"])
    label_tamanho.configure(text=TEXTOS[idioma_atual]["tamanho"])
    label_quantidade.configure(text=TEXTOS[idioma_atual]["quantidade"])
    checkbox_maiusculas.configure(text=TEXTOS[idioma_atual]["maiusculas"])
    checkbox_numeros.configure(text=TEXTOS[idioma_atual]["numeros"])
    checkbox_simbolos.configure(text=TEXTOS[idioma_atual]["simbolos"])
    botao_gerar.configure(text=TEXTOS[idioma_atual]["gerar"])
    botao_copiar.configure(text=TEXTOS[idioma_atual]["copiar"])
    label_senha_selecionada.configure(text=TEXTOS[idioma_atual]["senha_selecionada"])
    label_senhas_geradas.configure(text=TEXTOS[idioma_atual]["senhas_geradas"])
    atualizar_primeira_senha()

# ---------- Janela principal ----------
root = ctk.CTk()
root.title("Gerador de Senhas Moderno")
root.resizable(False, False)
root.geometry("600x600")  # tamanho fixo

# ---------- Título ----------
label_titulo = ctk.CTkLabel(root, text=TEXTOS[idioma_atual]["titulo"], font=ctk.CTkFont(size=20, weight="bold"))
label_titulo.pack(pady=15)

# ---------- Inputs ----------
frame_inputs = ctk.CTkFrame(root)
frame_inputs.pack(pady=10, padx=20, fill="x")

label_tamanho = ctk.CTkLabel(frame_inputs, text=TEXTOS[idioma_atual]["tamanho"])
label_tamanho.grid(row=0, column=0, padx=5, pady=5)
entry_tamanho = ctk.CTkEntry(frame_inputs, width=80)
entry_tamanho.grid(row=0, column=1, padx=5)
entry_tamanho.insert(0, "12")

label_quantidade = ctk.CTkLabel(frame_inputs, text=TEXTOS[idioma_atual]["quantidade"])
label_quantidade.grid(row=0, column=2, padx=5, pady=5)
entry_quantidade = ctk.CTkEntry(frame_inputs, width=80)
entry_quantidade.grid(row=0, column=3, padx=5)
entry_quantidade.insert(0, "5")

# ---------- Checkboxes ----------
var_maiusculas = ctk.BooleanVar(value=True)
var_numeros = ctk.BooleanVar(value=True)
var_simbolos = ctk.BooleanVar(value=True)

checkbox_maiusculas = ctk.CTkCheckBox(root, text=TEXTOS[idioma_atual]["maiusculas"], variable=var_maiusculas)
checkbox_maiusculas.pack(anchor="w", padx=50)
checkbox_numeros = ctk.CTkCheckBox(root, text=TEXTOS[idioma_atual]["numeros"], variable=var_numeros)
checkbox_numeros.pack(anchor="w", padx=50)
checkbox_simbolos = ctk.CTkCheckBox(root, text=TEXTOS[idioma_atual]["simbolos"], variable=var_simbolos)
checkbox_simbolos.pack(anchor="w", padx=50)

# ---------- Botões ----------
frame_botoes = ctk.CTkFrame(root)
frame_botoes.pack(pady=15)

botao_gerar = ctk.CTkButton(frame_botoes, text=TEXTOS[idioma_atual]["gerar"], command=gerar_senhas, width=150)
botao_gerar.grid(row=0, column=0, padx=10)
botao_copiar = ctk.CTkButton(frame_botoes, text=TEXTOS[idioma_atual]["copiar"], command=copiar_senha, width=150)
botao_copiar.grid(row=0, column=1, padx=10)

# ---------- Tema ----------
ctk.CTkLabel(root, text=TEXTOS[idioma_atual]["tema"]).pack(pady=(10,0))
tema_combo = ctk.CTkOptionMenu(root, values=["light", "dark"], command=mudar_tema)
tema_combo.set("light")
tema_combo.pack(pady=5)

# ---------- Idioma ----------
ctk.CTkLabel(root, text="Idioma / Language:").pack(pady=(10,0))
idioma_combo = ctk.CTkOptionMenu(root, values=["pt", "en"], command=mudar_idioma)
idioma_combo.set("pt")
idioma_combo.pack(pady=5)

# ---------- Senha selecionada ----------
label_senha_selecionada = ctk.CTkLabel(root, text=TEXTOS[idioma_atual]["senha_selecionada"])
label_senha_selecionada.pack()
entry_senha = ctk.CTkEntry(root, width=300)
entry_senha.pack(pady=5)

label_forca = ctk.CTkLabel(root, text=f"{TEXTOS[idioma_atual]['forca']}")
label_forca.pack()

# ---------- TextBox para senhas ----------
label_senhas_geradas = ctk.CTkLabel(root, text=TEXTOS[idioma_atual]["senhas_geradas"])
label_senhas_geradas.pack(pady=(10,0))
text_senhas = ctk.CTkTextbox(root, width=500, height=150)
text_senhas.pack(pady=5)

# ---------- Rodar ----------
root.mainloop()
