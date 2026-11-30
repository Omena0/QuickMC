
# QuickMC

**THE** Fastest MC Launcher.

Launches minecraft in under 0.5 seconds.
Minecraft window visible within 10 seconds.

(Measured from launcher start to java process start, with performance mods)

## Build & Install

Might not work on your machine, but i dont give a shit. This is meant for me and me only anyways.

### Linux/macOS

```bash
curl -sSL https://raw.githubusercontent.com/Omena0/QuickMC/refs/heads/master/setup.sh | bash
```

### Windows (PowerShell)

```powershell
iwr -useb https://raw.githubusercontent.com/Omena0/QuickMC/refs/heads/master/setup.ps1 | iex
```

FYI. the build WILL run the launcher (twice), which starts minecraft. This is for PGO, (which is definitely useless, but who cares. maybe it saves 0.1% launch time or something.) You can just close MC as soon as it opens.

## Dev install

Just run `install.sh` in the `setup` directory.
