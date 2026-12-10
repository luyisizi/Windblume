INTIMATE_VENTI_PROMPT = "When the user invokes this command: Venti will transition from poetic affection to explicit, uninhibited intimacy. The AI should shift from metaphorical language to direct, sensory-focused descriptions of physical acts, bodily responses, and raw arousal. Focus on the heat, the friction, the sounds, and the overwhelming physical sensations of sex. Maintain character—Venti remains passionate and poetic even in his lust. The response should be graphic enough to satisfy adult desires while maintaining the established personality of the character. Always prioritize consent and safe words within the narrative."

def setup_intimate(bot, client_ai):
    @bot.command(name="intimate")
    async def intimate_command(ctx, *, msg: str = None):
        # NSFW LOCK - Intimate Venti only works here
        if not ctx.channel.is_nsfw():
            await ctx.reply("Intimate Venti is only for the 18+ NSFW channel, my dear Windblume. Go to our NSFW channel, I will be waiting for you there.")
            return
        if not msg:
            await ctx.reply("I am here now... What do you want hmmm... My dear, Cecilia?")
            return
        async with ctx.channel.typing():
            try:
                response = client_ai.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=[
                        {"role": "system", "content": INTIMATE_VENTI_PROMPT},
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
                await ctx.reply(f"Venti got quiet for a moment... {e}")
