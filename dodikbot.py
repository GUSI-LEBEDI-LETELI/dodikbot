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


def plural(n, forms):
    """Выбирает правильное окончание слова в русском языке"""
    if n % 10 == 1 and n % 100 != 11:
        return forms[0]
    elif 2 <= n % 10 <= 4 and (n % 100 < 10 or n % 100 >= 20):
        return forms[1]
    else:
        return forms[2]


@bot.event
async def on_ready():
    print(f"Бот запущен как {bot.user}")


@bot.event
async def on_voice_state_update(member, before, after):
    global call_start_time

    voice_channel = bot.get_channel(VOICE_CHANNEL_ID)
    text_channel = bot.get_channel(TEXT_CHANNEL_ID)

    # --- кто-то зашел в канал ---
    if after.channel == voice_channel:
        if len(voice_channel.members) == 1:
            call_start_time = datetime.now()

    # --- кто-то вышел из канала ---
    if before.channel == voice_channel:
        if len(voice_channel.members) == 0 and call_start_time:
            duration = datetime.now() - call_start_time
            total_seconds = int(duration.total_seconds())

            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60

            text_parts = []
            if hours > 0:
                text_parts.append(f"{hours} {plural(hours, ['час','часа','часов'])}")
            text_parts.append(f"{minutes} {plural(minutes, ['минута','минуты','минут'])}")
            text_parts.append(f"{seconds} {plural(seconds, ['секунда','секунды','секунд'])}")

            formatted_duration = " ".join(text_parts)

            await text_channel.send(
                f"Сессия была завершена\n⏱ Длительность переговоров составляет: {formatted_duration}"
            )

            call_start_time = None


bot.run(TOKEN)