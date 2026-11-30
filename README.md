
# QuickMC

**THE** Fastest MC Launcher.

Launches minecraft in under 0.5 seconds.
Minecraft window visible within ~10 seconds.

(Measured from launcher start to java process start, with performance mods)

<details>
<summary>
<h2>Video
</summary>

<video src="https://github.com/user-attachments/assets/c97e594f-efe1-4664-ab78-1a59e8cc53c4" width="320" height="240" controls></video>
<sup>(i got kinda unlucky with the launch speed for QuickMC here, so its not quite under 10 seconds.)</sup>>
</details>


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
