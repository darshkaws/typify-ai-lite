import discord
from discord.ext import commands


class General(commands.Cog):
    """General / info commands."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(name="about", description="About Typify")
    async def about(self, ctx: commands.Context) -> None:
        embed = discord.Embed(
            title="About Typify",
            description="AI-powered personality engine & social graph (Lite repo).",
            color=discord.Color.purple(),
        )
        embed.add_field(
            name="Dashboard",
            value="[typifyai.com](https://typifyai.com/)",
            inline=False,
        )
        await ctx.send(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(General(bot))
