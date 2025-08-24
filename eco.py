import discord
from discord.ext import commands
import os, random
import requests

from discord.ext import commands
import os, random

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
@bot.command()
async def eco(ctx):
     img_name = random.choice(os.listdir('images'))
     with open(f'images/{img_name}', 'rb') as f:
          picture = discord.file(f)
     bilgi = ["Ormanları koruyun. Fotosentez dünyadaki tek oksijen kaynağıdır.", "Plastik atığını ve ambalajları azaltın.", "karbon ayak izinizi azaltın"]
     bilgiler = random.choice(bilgi)
     await ctx.send(content =bilgiler, file = picture)

bot.run("tokenını buraya ekleyebilirsin!")
