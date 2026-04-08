import discord
from discord.ext import commands
from datetime import datetime
import os

TOKEN = os.getenv("TOKEN")

VOICE_CHANNEL_ID = 1490827558743310380  # гс канал
TEXT_CHANNEL_ID = 1491428826591268884   # куда писать

intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

call_start_time = None  # время начала звонка


@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")


@bot.event
async def on_voice_state_update(member, before, after):
    global call_start_time

    # проверяем только нужный канал
    voice_channel = bot.get_channel(VOICE_CHANNEL_ID)
    text_channel = bot.get_channel(TEXT_CHANNEL_ID)

    # --- кто-то зашел в канал ---
    if after.channel == voice_channel:
        if len(voice_channel.members) == 1:
            # первый человек → старт звонка
            call_start_time = datetime.now()

    # --- кто-то вышел из канала ---
    if before.channel == voice_channel:
        if len(voice_channel.members) == 0 and call_start_time:
            # последний вышел → конец звонка
            duration = datetime.now() - call_start_time

            minutes = duration.seconds // 60
            seconds = duration.seconds % 60

            await text_channel.send(
                f"📞 Звонок завершён\n⏱ Длительность: {minutes} мин {seconds} сек"
            )

            call_start_time = None


bot.run(TOKEN)