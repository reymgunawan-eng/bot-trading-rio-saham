import os

import discord
from discord.ext import commands

from dotenv import load_dotenv

load_dotenv()


intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="/",
    intents=intents
)


TOKEN = os.getenv("DISCORD_TOKEN")


def run():

    from discordbot.commands import setup_commands

    setup_commands(bot)

    bot.run(TOKEN)