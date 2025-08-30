import telebot
import time
import random
import os

# =========== ÁREA DE CONFIGURAÇÃO (FINAL E CORRETA) ===========
TOKEN = "8361995187:AAH-zOb6TSIWbyT5mVNbaj6wXO0Gsy8J3KI" # Token do @GerenteDoMeuGrupoAnaBot (8361...)
CHAT_ID = "-1002765666559" # ID do grupo "Isabelle - prévias"
INTERVALO_ENTRE_POSTS_EM_MINUTOS = 60 # RITMO NORMAL: 1 POST POR HORA

# =========== ARSENAL DE POSTS (JÁ ORGANIZADO) ===========
# A lista de file_ids que garimpamos.
posts = [
    # Post 1
    {"legenda": "A cidade dorme, mas a putaria não 🔥\n Clica aqui pra ver o que acontece na minha cama 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMbaK3HRs7Pe2iGaOGl5aY9U5fFHNAAAnauMRujbHFFJhlF8omNmoYBAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 2
    {"legenda": "Pra sua insônia... 😈 Duvido você dormir depois de assistir a isso.\n Clica embaixo 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMcaK3HQEedEOxI9NMuNX6VJe9zUAwAAnWuMRujbHFFHwUfkVJBLVQBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 3
    {"legenda": "A essa hora, só os pervertidos estão acordados. \n Isso é pra você... 😏👉", "midia": "AgACAgEAAyEFAASo7DjxAAMdaK3HNk8SM715yH6X5GXG28wtXscAAnSuMRujbHFFiUsrhYzbkCUBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 4
    {"legenda": "A vizinha ouviu uns barulhos estranhos... \n Quer saber o motivo? 🤫👇", "midia": "AgACAgEAAyEFAASo7DjxAAMeaK3ExYuQHqAzmK39kdQJEjbC_vgAAleuMRujbHFFGx6mBqFYqZ8BAAMCAAN5AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 5
    {"legenda": "Vazou 💣 Me filmaram sem eu saber. \n Clica rápido antes que eu apague! 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMfaK3ExSW38f_2vDrIV80BDdTnwfwAAlquMRujbHFF5nAPZKMoUM4BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 6
    {"legenda": "O vídeo que o Telegram quer banir 🔞 Censura não tem vez aqui. \n Olha embaixo 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMgaK3HExo6_Vbzs_AeZb8mgaYbA74AAnOuMRujbHFFCHuoODX5eycBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 7
    {"legenda": "Seu despertador tocou? Tenho um jeito melhor de te acordar... 💦 \n Clica aqui 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMhaK3ExRD_71spUQ26a5QnJXbOGkYAAlKvMRuxinBFzPcrj9p-caEBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 8
    {"legenda": "Café da manhã tá servido 😈 Mas o prato principal é outro... \n Clica no botão 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMiaK3HBks3TR0iMJUWXQMNVOoz9qgAAnKuMRujbHFF_Zi2ZaCgDgMBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 9
    {"legenda": "Indo pro trabalho? Assiste isso no banheiro. Ninguém precisa saber... \n😏👇", "midia": "AgACAgEAAyEFAASo7DjxAAMjaK3FxDApjMv8Mjl-RiWs9vu5oHcAAnGuMRujbHFFIS-R6gABhrmRAQADAgADeAADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 10
    {"legenda": "Meu chefe não pode nem sonhar que eu gravei isso na empresa \n🤫 Clica pra ver o perigo 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMkaK3FuAeySfjB6JoflizlNONx0tgAAnCuMRujbHFFXeCXgTp6hI4BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 11
    {"legenda": "Reunião chata? Foge pro meu VIP que a diversão é garantida \n🔥 Olha a saída aqui embaixo 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMlaK3Fn3hIWkMVsu3V2htot9f0JxoAAm-uMRujbHFFY9S14Nxt0w0BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 12
    {"legenda": "A aposta era que eu não teria coragem de postar. Perderam. \n💣 Clica e confere 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMmaK3FlodUfNw_P5aSdOgkNYbbvKgAAm6uMRujbHFFghR5XNkSmBsBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 13
    {"legenda": "Sua pausa pro almoço ficou muito mais interessante agora... \n🔥😏👇", "midia": "AgACAgEAAyEFAASo7DjxAAMnaK3FjWsdyxtJREyhOlGgj27OblYAAm2uMRujbHFFTBJQcTvDY9ABAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 14
    {"legenda": "Isso deveria ser ILEGAL de tão gostoso 🔞 \n Acesso liberado só pros mais rápidos 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMoaK3FgV8AAYoNzegrwxEX5T649vZlAAJsrjEbo2xxRbWEFWxhgsdZAQADAgADeAADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 15
    {"legenda": "Se alguém te pegar vendo isso, diz que é um documentário 🤫\n Clica no botão pra assistir 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMpaK3Fed-rxqxqnd8Q3w7FMoAEfZYAAmuuMRujbHFFskQoKNsGF-8BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 16
    {"legenda": "Tô sozinha em casa e me deu uma ideia... 😈 \n O resultado tá no link. Clica 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMqaK3FZ7XmS6LwDEyb8Xdkd093aAgAAmquMRujbHFFEEW0XbzlflgBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 17
    {"legenda": "Aquele momento da tarde que bate um tédio... \n Resolvi seu problema 💦👇", "midia": "AgACAgEAAyEFAASo7DjxAAMraK3FTsgHGhN060OoLWrYEtVzsuAAAmmuMRujbHFF7XZd7N9VaYABAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 18
    {"legenda": "Fim do expediente. Hora de relaxar e fazer umas coisas erradas... \n 🔥 Clica aqui 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMsaK3FRMi7Hxgm1KT72CvafBwss2AAAmiuMRujbHFFka9sLwABxOcnAQADAgADeAADNgQ", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 19
    {"legenda": "Chegou em casa? Tira a roupa e vem ver o que eu preparei pra você \n 😏🔥👇", "midia": "AgACAgEAAyEFAASo7DjxAAMtaK3FNzVDyoLwdu5xMYHwB7WI098AAmeuMRujbHFFYJqwdx2arDYBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 20
    {"legenda": "Isso é um convite 😈 O resto da noite depende de você \n clique no botão aqui embaixo 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMuaK3FI2ps6Z7wxzMviIAuql9HusUAAmauMRujbHFFicgRb3hVvcYBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 21
    {"legenda": "Meu vídeo mais pedido. Atendendo a ordens... e eu gosto de obedecer 💦 \n Clica 👇", "midia": "AgACAgEAAyEFAASo7DjxAAMvaK3FBFyI33lKssSUYdih-lg5ikgAAmWuMRujbHFFKMuFsGU2cbsBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 22
    {"legenda": "Agora que as crianças dormiram, a brincadeira dos adultos começa 🔞 \n Clica pra entrar no quarto 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMwaK3E86JMEQJSWfA-05ldp2Z6H_UAAmSuMRujbHFFB_plNKDjjv0BAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 23
    {"legenda": "Sem censura, sem limites, sem frescura.\n Só o puro suco do proibido 💣👇", "midia": "AgACAgEAAyEFAASo7DjxAAMgaK3HExo6_Vbzs_AeZb8mgaYbA74AAnOuMRujbHFFCHuoODX5eycBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
    # Post 24
    {"legenda": "A última chamada da noite. Vai encarar ou vai dormir sonhando? 🔥 \n A decisão tá no botão 👉", "midia": "AgACAgEAAyEFAASo7DjxAAMhaK3ExRD_71spUQ26a5QnJXbOGkYAAlKvMRuxinBFzPcrj9p-caEBAAMCAAN4AAM2BA", "texto_botao": "🔥 MEU VIP 🔥", "link_botao": "https://t.me/ISABELLEVIPGRUPOBOT"},
]


# Daqui pra baixo, o motor da máquina.
# ---------------------------------------------------------------------
bot = telebot.TeleBot(TOKEN)

print(">>> BOT DE PRODUÇÃO INICIADO. Operação 100% interna e à prova de falhas. <<<")

while True:
    try:
        post_aleatorio = random.choice(posts)
        markup = telebot.types.InlineKeyboardMarkup()
        btn = telebot.types.InlineKeyboardButton(text=post_aleatorio["texto_botao"], url=post_aleatorio["link_botao"])
        markup.add(btn)
        
        # Usando send_photo, que agora vai funcionar perfeitamente com os file_ids de foto.
        bot.send_photo(CHAT_ID, photo=post_aleatorio['midia'], caption=post_aleatorio['legenda'], reply_markup=markup)
        print(f"Post enviado: {post_aleatorio['legenda']}")
        
        print(f"Próximo post em {INTERVALO_ENTRE_POSTS_EM_MINUTOS} minutos...")
        time.sleep(INTERVALO_ENTRE_POSTS_EM_MINUTOS * 60)
        
    except Exception as e:
        print(f"Ocorreu um erro: {e}. Verificando o file_id: {post_aleatorio.get('midia', 'N/A')}")
        time.sleep(30)