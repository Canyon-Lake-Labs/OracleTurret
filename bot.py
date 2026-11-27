import discord
from discord.ext import commands
import os
import random
import asyncio
import time


# ---------------------------
# Files
# ---------------------------

def load_file(name):

    try:
        with open(name, "r") as file:
            return [
                line.strip()
                for line in file
                if line.strip()
            ]

    except FileNotFoundError:
        return []


TOKEN = os.environ.get("DISCORD_TOKEN", "").strip() or (load_file("key.txt")[0] if load_file("key.txt") else "")

WHITELIST = [
    x.lower()
    for x in load_file("whitelist.txt")
]


CHANNEL_IDS = [
    int(x)
    for x in load_file("channelids.txt")
]


# ---------------------------
# Config
# ---------------------------

WELCOME_CHANNEL = "general"
AUTO_ROLE = "Member"

START_TIME = time.time()


# ---------------------------
# Bot Setup
# ---------------------------

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


bot = commands.Bot(
    command_prefix="!",
    intents=intents
)



# ---------------------------
# Security
# ---------------------------

def is_whitelisted(user):

    return user.name.lower() in WHITELIST



# ---------------------------
# Startup
# ---------------------------

@bot.event
async def on_ready():

    print(f"Logged in as {bot.user}")
    print("Oracle Turret online.")

    await bot.change_presence(
        status=discord.Status.dnd,
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="the server"
        )
    )



# ---------------------------
# Message Monitor
# ---------------------------

@bot.event
async def on_message(message):

    if message.author == bot.user:
        return


    await bot.process_commands(message)



# ---------------------------
# Operator Console
# ---------------------------

async def console():

    await bot.wait_until_ready()


    print("""
===========================
 Oracle Turret Console
===========================

Commands:

send
status
help
exit

""")


    while True:


        cmd = await asyncio.to_thread(
            input,
            "[ORACLE CMD] "
        )


        if cmd == "send":


            print("Available channels:")

            for c in CHANNEL_IDS:
                print(c)


            channel_id = int(
                input("Channel ID: ")
            )


            message = input(
                "Message: "
            )


            channel = bot.get_channel(
                channel_id
            )


            if channel:

                await channel.send(
                    message
                )

                print(
                    "[SENT]"
                )


            else:

                print(
                    "Channel not found"
                )



        elif cmd == "status":

            uptime = int(
                time.time() - START_TIME
            )


            print(
                f"""
Bot: {bot.user}
Servers: {len(bot.guilds)}
Uptime: {uptime}s
"""
            )



        elif cmd == "help":

            print(
"""
send - Send message
status - Bot status
exit - Shutdown
"""
            )



        elif cmd == "exit":

            await bot.close()
            break



# ---------------------------
# Welcome
# ---------------------------

@bot.event
async def on_member_join(member):


    role = discord.utils.get(
        member.guild.roles,
        name=AUTO_ROLE
    )


    if role:

        await member.add_roles(role)



    channel = discord.utils.get(
        member.guild.text_channels,
        name=WELCOME_CHANNEL
    )


    if channel:

        await channel.send(
            f"👋 Welcome {member.mention}!"
        )



# ---------------------------
# Fun Commands
# ---------------------------

@bot.command()
async def ping(ctx):

    await ctx.send(
        "🏓 Pong!"
    )



@bot.command()
async def roll(ctx):

    await ctx.send(
        f"🎲 {random.randint(1,6)}"
    )



@bot.command()
async def joke(ctx):

    await ctx.send(
        random.choice([
            "Computer virus jokes are spreading.",
            "Servers hate cold boots.",
            "A programmer walked into a bar... and forgot the password."
        ])
    )



# ---------------------------
# Admin Commands
# ---------------------------

@bot.command()
async def kick(ctx, member:discord.Member, *, reason="No reason"):


    if not is_whitelisted(ctx.author):

        await ctx.send(
            "❌ Oracle Turret: Clearance denied."
        )

        return



    await member.kick(
        reason=reason
    )


    await ctx.send(
        f"👢 Removed {member.mention}"
    )




@bot.command()
async def ban(ctx, member:discord.Member, *, reason="No reason"):


    if not is_whitelisted(ctx.author):

        await ctx.send(
            "❌ Clearance denied."
        )

        return



    await member.ban(
        reason=reason
    )


    await ctx.send(
        f"🔨 Banned {member.mention}"
    )




@bot.command()
async def clear(ctx, amount:int):


    if not is_whitelisted(ctx.author):

        await ctx.send(
            "❌ Clearance denied."
        )

        return



    await ctx.channel.purge(
        limit=amount+1
    )


# ---------------------------
# Info
# ---------------------------

@bot.command()
async def whoami(ctx):

    await ctx.send(
        f"""
🤖 Oracle Turret Identity Report

User: {ctx.author}
ID: {ctx.author.id}
"""
    )



@bot.command()
async def botinfo(ctx):

    await ctx.send(
        f"""
🤖 Oracle Turret

Servers:
{len(bot.guilds)}

Users:
{len(bot.users)}

Status:
Operational
"""
    )



# ---------------------------
# Errors
# ---------------------------

@bot.event
async def on_command_error(ctx,error):

    if isinstance(error, commands.MissingRequiredArgument):

        await ctx.send(
            "❌ Missing argument."
        )

    else:

        raise error



# ---------------------------
# Run
# ---------------------------

async def main():

    async with bot:

        bot.loop.create_task(
            console()
        )

        await bot.start(
            TOKEN
        )


asyncio.run(main())