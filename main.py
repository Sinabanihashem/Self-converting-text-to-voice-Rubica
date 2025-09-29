import nest_asyncio
nest_asyncio.apply()

import aiohttp
import urllib.parse
from rubpy import Client, filters
from rubpy.types import Update

bot = Client(name='tts_bot')
timer_delete = 10

@bot.on_message_updates(filters.text)
async def handle_message(update: Update):
    if "ویس" not in update.text:
        return

    text = update.text.split("ویس", 1)[1].strip()
    if not text:
        await update.reply("❗️ لطفاً متنی برای تولید ویس وارد کنید.", auto_delete=timer_delete)
        return

    api_url = f"https://hakhamanesh-bot.ir/api/voice?text={urllib.parse.quote(text)}"

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(api_url) as response:
                if response.status != 200:
                    await update.reply("خطا در ارتباط با وب‌سرویس.", auto_delete=timer_delete)
                    return

                data = await response.json()
                if data.get("ok") and data.get("audio_url"):
                    voice_url = data["audio_url"]
                    await bot.send_voice(
                        object_guid=update.object_guid,
                        voice=voice_url,
                        caption=f"متن شما: {text}",
                    )
                else:
                    await update.reply("❌ مشکلی پیش آمد. صوت تولید نشد.", auto_delete=timer_delete)
    except Exception as e:
        await update.reply(f"⚠️ خطا: {e}", auto_delete=timer_delete)

bot.run()
