from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Esta función responde cuando escribes /hola en Telegram
async def hola(update: Update, context: ContextTypes.DEFAULT_TYPE):
    nombre = update.effective_user.first_name
    await update.message.reply_text(f"¡Hola {nombre}! Soy tu bot Tony_12_bot y ya estoy funcionando.")

if __name__ == '__main__':
    # PEGA AQUÍ TU TOKEN (el que sale en tu captura)
    TOKEN = "8326470207:AAE_kRH89umsWAoPVR88J1N3EkZmJx2s5zg"
    
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Registramos el comando /hola
    app.add_handler(CommandHandler('hola', hola))
    
    print("Bot encendido... Anda a Telegram y escribe /hola")
    app.run_polling()
