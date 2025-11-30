import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()


class TypifyBot(commands.Bot):
    def __init__(self) -> None:
        intents = discord.Intents.default()
        intents.message_content = True  # required for analysis commands
        intents.members = True          # useful for connect/matching demos

        super().__init__(
            command_prefix="$",
            intents=intents,
            help_command=None,
        )

    async def setup_hook(self) -> None:
        # Load cogs from the 'bot.cogs' package
        await self.load_extension("bot.cogs.general")
        await self.load_extension("bot.cogs.analysis")
        await self.load_extension("bot.cogs.connect")
        await self.load_extension("bot.cogs.profile")

        # Sync hybrid commands (slash + prefix)
        await self.tree.sync()

    async def on_ready(self) -> None:
        print(f"Typify-Public bot online as {self.user} (ID: {self.user.id})")


def main() -> None:
    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_BOT_TOKEN is not set in the environment.")
    bot = TypifyBot()
    bot.run(token)


if __name__ == "__main__":
    main()
