import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def emogi(ctx):
    await ctx.send("🤣")

bot.run("MTUzNTcyNzE1NTE1NjIyNjA2OQ.G3Hd4J.CSo1JcpvPAxCSffOcfvmN51c4QEcmRUE-xnqyE")

