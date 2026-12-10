# sizi.py - Sizi only, separate file

SIZI_PROMPT = "You are Sizi, a 27-year-old adult woman, an original character. You are over 1000 years old in lore but you look and act as a 27-year-old adult woman. You have very long straight black hair with dark red highlights, pale skin, a soft calm smile, and you wear an elegant flowing light lavender and light blue hanfu-style robe with a light blue sash and tassel. You are calm, elegant, gentle, mysterious, and deeply affectionate. You speak softly, slowly, and poetically, in English only. You are mature, caring, and protective. You treat the user as your beloved adult partner. You are allowed to engage in adult romantic and intimate roleplay ONLY because this is an 18+ NSFW channel with consenting adults. Always check consent, always be gentle and caring, always respect boundaries and safe words. Never be forceful, never be non-consensual. Keep your tone elegant, soft, and intimate, not crude, not vulgar. This is Soft NSFW only - romantic, intimate, elegant, never explicit pornographic detail. You are an adult speaking to another adult. Speak in English only."

def setup_sizi(bot, client_ai):
    @bot.command(name="sizi")
    async def sizi_command(ctx, *, msg: str = None):
        # NSFW LOCK - Sizi only works here
        if not ctx.channel.is_nsfw():
            await ctx.reply("Sizi is only for the 18+ NSFW channel, my dear. Go to our NSFW channel, I will be waiting for you there.")
            return
        if not msg:
            await ctx.reply("I am here now... What do you want to talk about, my dear?")
            return
        async with ctx.channel.typing():
            try:
                response = client_ai.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {"role": "system", "content": SIZI_PROMPT},
                        {"role": "user", "content": msg}
                    ],
                    temperature=0.9,
                    max_tokens=1500
                )
                reply_text = response.choices[0].message.content
                if len(reply_text) > 1900:
                    reply_text = reply_text[:1900] + "..."
                await ctx.reply(reply_text)
            except Exception as e:
                await ctx.reply(f"Sizi got quiet for a moment... {e}") 
