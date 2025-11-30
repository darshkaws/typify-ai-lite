import discord
from discord.ext import commands

from bot.utils.db import get_db_connection, get_user_id


class Profile(commands.Cog):
    """Commands for viewing a user's profile."""

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="profile",
        description="View your psychological profile (demo).",
    )
    async def profile(self, ctx: commands.Context) -> None:
        user_id = get_user_id(ctx.author.id, ctx.author.name)
        if not user_id:
            await ctx.send("No profile found. Run /analyze first (demo).")
            return

        conn = get_db_connection()
        if not conn:
            await ctx.send("Database connection unavailable in this demo.")
            return

        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                """
                SELECT analysis_result
                FROM full_analysis_results
                WHERE user_id = %s
                ORDER BY id DESC
                LIMIT 1
                """,
                (user_id,),
            )
            result = cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

        if result and result.get("analysis_result"):
            desc = result["analysis_result"][:4000]
        else:
            desc = (
                "No stored analysis found. In production, this displays your full Typify profile "
                "computed from passive + active data."
            )

        embed = discord.Embed(
            title=f"Profile for {ctx.author.name}",
            description=desc,
            color=discord.Color.blue(),
        )
        await ctx.send(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Profile(bot))
