import discord
from discord.ext import commands

# -----------------------
# 1. Bot token
# -----------------------
TOKEN = "MTQzOTU1NzY0MjYyMzEyNzY4Mw.GSkCUq.6S_hbq4ZW5RUtPBaXZrWmF9WdlgpDFyHo4VDs0"  # replace with your token

# -----------------------
# 2. Jobs database
# player_name: [job1, job2, ...]
jobs = {}

# Job descriptions
job_descriptions = {
    "Fisherman": "can make piles, slot size: 1",
    "Diver": "can go into pit to catch fish, slot size: 2",
    "Pro Gambeler": "may add/remove 1 ball from wheel, 1-time use, slot size: 3+50%, not mimeable",
    "Portalmaster": "nether overlord, only 1 allowed, slot size: 100%, not mimeable",
    "Hasmat Engeneer": "can yeet radiation bombs, has hasmat suit, 5 min cooldown, slot size: 3",
    "Hasmat Worker": "no ability, has hasmat suit, slot size: 1",
    "Engeneer": "can make tech, slot size: 2",
    "Wizard": "can cast spells, slot size: 50%",
    "Mime": "can copy the last action another job did, slot size: 2"
}

# -----------------------
# 3. Set up intents
# -----------------------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -----------------------
# 4. On ready
# -----------------------
@bot.event
async def on_ready():
    print(f"{bot.user} is online!")

# -----------------------
# 5. !job command
# -----------------------
@bot.command(name="job")
async def get_job(ctx, *, player_name: str):
    player_name = player_name.title()
    if player_name in jobs:
        player_jobs = jobs[player_name]
        response = f"{player_name}: "
        response += ", ".join([f"{job} ({job_descriptions.get(job,'No description')})" for job in player_jobs])
        await ctx.send(response)
    else:
        await ctx.send(f"No jobs found for {player_name}")

# -----------------------
# 6. !addjob command
# -----------------------
@bot.command(name="addjob")
async def add_job(ctx, player_name: str, *, job_name: str):
    player_name = player_name.title()
    job_name = job_name.title()
    if job_name not in job_descriptions:
        await ctx.send(f"{job_name} is not a valid job.")
        return
    if player_name not in jobs:
        jobs[player_name] = []
    if job_name in jobs[player_name]:
        await ctx.send(f"{player_name} already has the job {job_name}.")
        return
    jobs[player_name].append(job_name)
    await ctx.send(f"Added {job_name} to {player_name}.")

# -----------------------
# 7. !removejob command
# -----------------------
@bot.command(name="removejob")
async def remove_job(ctx, player_name: str, *, job_name: str):
    player_name = player_name.title()
    job_name = job_name.title()
    if player_name not in jobs or job_name not in jobs[player_name]:
        await ctx.send(f"{player_name} does not have the job {job_name}.")
        return
    jobs[player_name].remove(job_name)
    await ctx.send(f"Removed {job_name} from {player_name}.")

# -----------------------
# 8. !jobslist command
# -----------------------
@bot.command(name="jobslist")
async def list_jobs(ctx):
    if not jobs:
        await ctx.send("No jobs assigned yet.")
        return
    response = ""
    for player, player_jobs in jobs.items():
        response += f"{player}: {', '.join(player_jobs)}\n"
    await ctx.send(response)

# -----------------------
# 9. Run bot
# -----------------------
bot.run(TOKEN)
