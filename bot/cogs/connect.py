import discord
from discord.ext import commands
import numpy as np

from bot.utils.db import get_user_id
from bot.config import MATCH_WEIGHTS


class Connect(commands.Cog):
    """
    Demo of the Connect / Matching feature.

    Shows the mathematical structure of the matching algorithm:
    - vectorization of traits
    - cosine similarity
    - weighting
    """

    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    def normalize_similarity_scores(self, similarity_scores):
        """Normalize scores using Z-Score."""
        mean_score = np.mean(similarity_scores)
        std_dev_score = np.std(similarity_scores)

        if std_dev_score == 0:
            return [0] * len(similarity_scores)

        return [(score - mean_score) / std_dev_score for score in similarity_scores]

    def calculate_similarity(self, user_profile: dict, match_profile: dict) -> float:
        """
        Calculates vector similarity between two user profiles.
        Uses cosine similarity on OCEAN traits.
        """

        def safe_cosine_similarity(a, b):
            norm_a = np.linalg.norm(a)
            norm_b = np.linalg.norm(b)
            if norm_a < 1e-8 or norm_b < 1e-8:
                return 0.0
            return float(np.dot(a, b) / (norm_a * norm_b))

        traits = ["Openness", "Conscientiousness", "Extraversion", "Agreeableness", "Neuroticism"]

        # Vectorize traits from a hypothetical DB JSON
        u_vec = np.array([user_profile.get("OCEAN", {}).get(t, 50) for t in traits], dtype=float)
        m_vec = np.array([match_profile.get("OCEAN", {}).get(t, 50) for t in traits], dtype=float)

        ocean_sim = safe_cosine_similarity(u_vec, m_vec)

        # Apply simplified weighting for the Lite repo
        total_score = ocean_sim * MATCH_WEIGHTS["O"]
        return total_score

    @commands.hybrid_command(
        name="connect",
        description="Find a psychological match (demo).",
    )
    @commands.cooldown(1, 300, commands.BucketType.user)
    async def connect(self, ctx: commands.Context) -> None:
        await ctx.defer()

        user_id = get_user_id(ctx.author.id, ctx.author.name)
        if not user_id:
            await ctx.send("Please run /analyze first to build a profile (demo).")
            return

        # In production:
        # - fetch many candidate profiles from DB
        # - compute similarity scores
        # - march through candidates under constraints
        # - DM or connect users in controlled settings

        await ctx.send(
            "Running vector-based matching algorithm on user base (demo). "
            "In production, this uses full personality vectors and constraints."
        )
        await ctx.send("Match found! (Demo placeholder.)")


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Connect(bot))
