@loader.tds
class ArchMod(loader.Module):
    """Arch Linux user module"""

    strings = {
        "name": "ArchUser"
    }
    
    @loader.command()
    async def archcmd(self, m):
        """Toggle arch messages"""
        await utils.asyncio.sleep(1)
        self.db.set("arch", "on", not self.db.get("arch", "on", False))
        if self.db.get("arch", "on", False):
            await m.edit("<emoji document_id=5211078941153974712>😨</emoji> ARCH MODE ACTIVATED")
        else:
            await m.edit("Arch mode deactivated <emoji document_id=5368495273578356245>😒</emoji>")

    @loader.watcher(no_stickers=True)
    async def watcher(self, m):
        if self.db.get("arch", "on", False) and m.out:
            await m.edit("i use arch, btw >w<")
