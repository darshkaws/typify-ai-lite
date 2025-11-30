import discord
from discord.ext import commands
from bot.config import ANALYSIS_SYSTEM_PROMPT  # imported to show structure, not used directly


class Analysis(commands.Cog):
    """Commands related to personality analysis."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    async def run_gpt_analysis(self, content: str, model: str = "gpt-5-mini") -> str:
        """
        Stub function. In production, this calls OpenAI with a proprietary prompt.

        Here we return a demo string so the public repo has no API dependency.
        """
        return (
            "**Analysis Complete (Demo Output)**\n\n"
            "In the private production repo, this function calls OpenAI with a "
            "long, proprietary system prompt and ~20k characters of user data."
        )

    @commands.hybrid_command(
        name="analyze",
        description="Analyze message history (demo).",
    )
    async def analyze(self, ctx: commands.Context, channels: str = None) -> None:
        await ctx.defer()
        # Production logic: scrape history from channels, sanitize, aggregate, etc.
        await ctx.send("Processing conversation data (demo)...")

        analysis_result = await self.run_gpt_analysis("demo text")
        await ctx.send(analysis_result)

    @commands.hybrid_command(
        name="questionnaire",
        description="Start the interactive personality test (demo).",
    )
    async def questionnaire(self, ctx: commands.Context) -> None:
        thread = await ctx.channel.create_thread(
            name=f"Typology - {ctx.author.name}",
            type=discord.ChannelType.public_thread,
        )
        await thread.send(
            "Starting questionnaire (demo). In production, this administers "
            "a structured sequence of questions with time windows."
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Analysis(bot))
