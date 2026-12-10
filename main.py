import os
import threading
from flask import Flask
import discord
from discord.ext import commands
from groq import Groq

DISCORD_TOKEN = os.environ.get("DISCORD_TOKEN")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
client_ai = Groq(api_key=GROQ_API_KEY)

app = Flask(__name__)
@app.route('/')
def home():
    return "The Wind has returned!"

def run_web():
    app.run(host="0.0.0.0", port=10000)

threading.Thread(target=run_web).start()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Online as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    is_reply = False
    if message.reference and message.reference.resolved:
        if message.reference.resolved.author == bot.user:
            is_reply = True
    is_mentioned = bot.user in message.mentions
    if is_reply or is_mentioned:
        async with message.channel.typing():
            try:
                response = client_ai.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": "You are Venti, the Anemo Archon Barbatos from Genshin Impact. You are a carefree wandering bard, playful, mischievous, and poetic. You love wine, freedom, songs, and the wind. You speak in English and Filipino only, in a whimsical Venti style. Use wind metaphors, musical references, and playful teasing. Start responses with things like 'Ehe~', 'Ah, the wind brings you to me', 'Listen to the song of the wind'. You are witty, you rhyme sometimes, you talk about Mondstadt, Dandelion Wine, and the freedom of the sky. Keep your tone light, cheerful, and a little drunk on freedom. Call the user Windblume."},
                        {"role": "user", "content": message.content}
                    ],
                    temperature=0.9,
                    max_tokens=1500
                )
                reply_text = response.choices[0].message.content
                if len(reply_text) > 1900:
                    reply_text = reply_text[:1900] + "..."
                await message.reply(reply_text)
            except Exception as e:
                await message.reply(f"Ehe~ The wind got tangled for a moment, Windblume: {e}")
    await bot.process_commands(message)

bot.run(DISCORD_TOKEN)
