import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Add as many keyword triggers and answers as you want!
# Format: "keyword to watch for": "Bot's reply"
KEYWORD_REPLIES = {
    "what is the ip": "You can join FlightSMP at **play.flightsmp.com**!",
    "whats the ip": "You can join FlightSMP at **play.flightsmp.com**!",
    "what's the ip": "You can join FlightSMP at **play.flightsmp.com**!",
    "server ip": "You can join FlightSMP at **play.flightsmp.com**!",
    "how to join": "Open Minecraft on 26.2, click Multiplayer -> Add Server, and enter **play.flightsmp.com**!",
    "what version": "26.2! But you can join on previous versions and newer versions!",
    "how to get keys": "Use `/vote` in-game or in <#827306807642423306> to vote for the server and earn free Crate Keys at /warp crates!",
    "is bedrock supported": "Bedrock Crossplay is currently not supported.",
    "how do i get a shop plot": "Ping a online mod to claim a shop plot",
    "shop plot": "Ping a online mod to claim a shop plot",
    "who is the owner": "Currently the 2 owners are Poke and Sas, They do lots to help our server, give them praise for their work!",
    "who are the owners": "Currently the 2 owners are Poke and Sas, They do lots to help our server, give them praise for their work!",
    "where do i make a ticket": "You can make a ticket in <#803449205712355348>!",
    "where is tickets": "You can make a ticket in <#803449205712355348>!",
    "how do i apply for staff": "You can apply for staff in <#1481017621276135616>, Good luck!",
    "where is staff applications": "You can apply for staff in <#1481017621276135616>, Good luck!",
    "can i apply for staff": "You can apply for staff in <#1481017621276135616>, Good luck!",
    "sacrifice cosmo": "Cosmo is the GOAT. He shall not be sacrificed. Take Localpizzaroll instead.",
    "sacrifice poke": "Please take him :DDDD",
    "sacrifice sas": "But who will buy flight?!!",
    "sacrifice edvin": "Hmmmm we like the swedish though...",
    "sacrifice poms": "But he built our beautiful spawn!",
    "sacrifice blazed": "He likes to go with poke, you can take him too",
    "sacrifice local": "Great Choice!! Let me prepare the ritual...",
    "sacrifice anya": "DO NOT TOUCH THE SACRED BROTHER.",
    "sacrifice ruby": "Nah, She's pretty nice but she might make a good sacrifice... Who knows?",
    "sacrifice mati": "Oooo another brilliant choice!! Viperk45 might be angry though!",
    "ocean liner": "I swear sas is way to addicted to these... It's becoming concerning!",
    "Ocean Liner": "I swear sas is way to addicted to these... It's becoming concerning!",
    "67": "Get out."
    
    
}

@bot.event
async def on_ready():
    print(f"{bot.user} is online and watching for keywords!")

@bot.event
async def on_message(message):
    # Ignore messages from the bot itself (or other bots)
    if message.author.bot:
        return

    msg = message.content.lower()

    # Check if any keyword is inside the user's message
    for keyword, answer in KEYWORD_REPLIES.items():
        if keyword in msg:
            await message.reply(answer)
            break  # Stops after the first match so it doesn't spam multiple replies

    await bot.process_commands(message)

bot.run(os.getenv("TOKEN"))
