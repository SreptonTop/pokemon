import os
from random import choice

import discord
from discord.ext import commands

from logic import Fighter, Pokemon, Wizard


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.command()
async def go(ctx):
    """Создать случайного покемона."""
    player_id = str(ctx.author.id)

    if player_id in Pokemon.pokemons:
        await ctx.reply("Ты уже создал себе покемона.")
        return

    pokemon_class = choice([Pokemon, Wizard, Fighter])
    pokemon = pokemon_class(player_id)
    picture = pokemon.show_img()

    if isinstance(picture, str) and picture.startswith(("https://", "http://")):
        embed = discord.Embed(description=pokemon.info())
        embed.set_image(url=picture)
        await ctx.send(embed=embed)
    else:
        await ctx.send(pokemon.info(), file=discord.File(picture))


@bot.command()
async def attack(ctx):
    """Атаковать игрока, ответив на его сообщение."""
    reference = ctx.message.reference
    if reference is None or reference.message_id is None:
        await ctx.send("Нажми «Ответить» на сообщении соперника и напиши `!attack`.")
        return

    pokemon = Pokemon.pokemons.get(str(ctx.author.id))
    if pokemon is None:
        await ctx.send("Сначала создай покемона командой `!go`.")
        return

    target_message = reference.resolved
    if not isinstance(target_message, discord.Message):
        try:
            target_message = await ctx.channel.fetch_message(reference.message_id)
        except discord.HTTPException:
            await ctx.send("Не удалось прочитать сообщение соперника.")
            return

    if target_message.author.id == ctx.author.id:
        await ctx.send("Выбери сообщение другого игрока.")
        return

    enemy = Pokemon.pokemons.get(str(target_message.author.id))
    if enemy is None:
        await ctx.send("У этого игрока ещё нет покемона.")
        return

    await ctx.send(pokemon.attack(enemy))


@bot.command()
async def info(ctx):
    """Показать информацию о своём покемоне."""
    pokemon = Pokemon.pokemons.get(str(ctx.author.id))
    if pokemon is None:
        await ctx.send("У тебя пока нет покемона. Напиши `!go`.")
        return

    await ctx.send(pokemon.info())


@bot.command()
async def feed(ctx):
    """Покормить своего покемона."""
    pokemon = Pokemon.pokemons.get(str(ctx.author.id))
    if pokemon is None:
        await ctx.send("У тебя пока нет покемона. Напиши `!go`.")
        return

    await ctx.send(pokemon.feed())


if __name__ == "__main__":
    bot.run(os.environ["DISCORD_TOKEN"])