import twitchio
from twitchio.ext import commands

class TwitchBot(commands.Bot):

    def __init__(self):
        super().__init__(
            token="oauth:hcydacdweut185ox6fakdaqckw9pvq",
            prefix="!",                        
            initial_channels=["twitch.tv/gaugaulive"]    
        )

    async def event_ready(self):
        """Déclenché quand le bot se connecte."""
        print(f"✅ Connecté en tant que : {self.nick}")

    # --- Commandes ---

    @commands.command()
    async def ping(self, ctx: commands.Context):
        """!ping → répond Pong!"""
        await ctx.send(f"Pong! 🏓 @{ctx.author.name}")

if __name__ == "__main__":
    bot = TwitchBot()
    bot.run()