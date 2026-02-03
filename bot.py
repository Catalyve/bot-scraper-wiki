import discord
import os
from discord.ext import commands
from scraper import extraire_liens_wiki
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

if TOKEN is None:
    raise ValueError("Le token n'a pas été trouvé dans .env")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Bot connecté en tant que {bot.user}")

@bot.command()
async def wiki(ctx, url: str):
    """Scrape les liens d'une page Wikipédia."""
    await ctx.send("Récupération des liens...")

    liens = extraire_liens_wiki(url)

    if isinstance(liens, str):
        await ctx.send(liens)
        return

    if len(liens) == 0:
        await ctx.send("Aucun lien trouvé.")
        return

    embed = discord.Embed(
        title="Liens trouvés",
        description=f"Page scrappée : {url}",
        color=0x3498db
    )

    for lien in liens[:20]:
        embed.add_field(name="→ Lien", value=lien, inline=False)

    await ctx.send(embed=embed)

bot.run(TOKEN)
