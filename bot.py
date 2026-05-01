import discord
from discord.ext import commands
from googletrans import Translator
import asyncio
import os
from dotenv import load_dotenv
from config import BOT_PREFIX, SOURCE_CHANNEL_ID, TARGET_CHANNELS, get_lang_meta

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=BOT_PREFIX, intents=intents)
translator = Translator()


def translate_text(text: str, dest: str) -> str:
    for _ in range(3):  # 최대 3회 재시도
        try:
            result = translator.translate(text, dest=dest)
            if result and result.text:
                return result.text
        except Exception:
            pass
    return text  # 번역 실패 시 원문 반환


def build_message(translated: str, dest_lang: str, author: discord.Member) -> str:
    dest_meta = get_lang_meta(dest_lang)
    return f"**{author.display_name}**: {translated}"


@bot.event
async def on_ready():
    print(f"✅ 봇 온라인: {bot.user}  (ID: {bot.user.id})")
    print(f"📡 소스 채널: {SOURCE_CHANNEL_ID}")
    print(f"📤 타겟 채널 수: {len(TARGET_CHANNELS)}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="Translating 🌐"
        )
    )


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if message.channel.id != SOURCE_CHANNEL_ID:
        await bot.process_commands(message)
        return

    content = message.content.strip()

    if (
        not content
        or content.startswith(BOT_PREFIX)
        or len(content) < 2
        or content.startswith("http://")
        or content.startswith("https://")
    ):
        await bot.process_commands(message)
        return

    async def send_to_channel(ch_id: int, lang: str):
        try:
            channel = bot.get_channel(ch_id)
            if channel is None:
                print(f"⚠️  채널 {ch_id} 를 찾을 수 없음")
                return

            translated = translate_text(content, lang)
            msg = build_message(translated, lang, message.author)
            await channel.send(msg)

        except Exception as e:
            print(f"❌ 채널 {ch_id} 전송 오류: {e}")

    tasks = [send_to_channel(ch_id, lang) for ch_id, lang in TARGET_CHANNELS.items()]
    await asyncio.gather(*tasks)

    await bot.process_commands(message)


if __name__ == "__main__":
    if not TOKEN:
        print("❌ .env에 DISCORD_TOKEN이 없습니다.")
    else:
        bot.run(TOKEN)
