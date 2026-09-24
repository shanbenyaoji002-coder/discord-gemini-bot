# -*- coding: utf-8 -*-
import os
import discord
from google import genai

DISCORD_TOKEN = os.environ.get('DISCORD_TOKEN')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

ai_client = genai.Client(api_key=GEMINI_API_KEY)
chat = ai_client.chats.create(model='gemini-3.6-flash')

@client.event
async def on_ready():
    print(f'ログイン成功！: {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    async with message.channel.typing():
        try:
            response = chat.send_message(message.content)
            await message.channel.send(response.text)
        except Exception as e:
            await message.channel.send(f'エラーが出ちゃった: {e}')

client.run(DISCORD_TOKEN)
