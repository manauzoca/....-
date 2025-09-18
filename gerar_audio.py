from gtts import gTTS

# ============================
# 1️⃣ Ler o roteiro do arquivo
# ============================
with open("roteiro.txt", "r", encoding="utf-8") as f:
    roteiro = f.read()

# ============================
# 2️⃣ Criar o áudio com gTTS
# ============================
tts = gTTS(text=roteiro, lang='pt-br')  # Português brasileiro

# ============================
# 3️⃣ Salvar como MP3
# ============================

arquivo_saida = "roteiro_pizzattolog.mp3"
tts.save(arquivo_saida)

print(f"✅ Áudio gerado com sucesso: {arquivo_saida}")