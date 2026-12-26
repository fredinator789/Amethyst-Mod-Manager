# inZOI Support

Adds inZOI (Steam app 2456740) as a game, including its icon. Requires Amethyst 2.6.6 or newer.

| Mod type | Recognised by | Destination |
| --- | --- | --- |
| ModKit and Lua script mods | `mod_manifest.json` | `Documents/inZOI/Mods/<Mod>/` in the Proton prefix |
| Classic pak mods | `.pak`, `.ucas`, `.utoc` without a manifest | `BlueClient/Content/Paks/~mods/` |
| Mod enabler | `dsound.dll`, `bitfix/` | `BlueClient/Binaries/Win64/` |

Archives without a mod folder, or with extra folders around it, are arranged
correctly during installation.

## Setup

1. Start inZOI once so that its Proton prefix exists.
2. Restart Amethyst after installing the plugin, then add inZOI as a game.

## Notes

- Keep the staging folder on the same drive as the game. Otherwise Amethyst
  falls back from hardlinks to symlinks.
- Classic pak mods also need a community mod enabler. ModKit mods do not.
