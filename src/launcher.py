"""Minecraft launcher functionality."""

import os
import subprocess
import sys
from typing import Any

import minecraft_launcher_lib as mcl
from minecraft_launcher_lib.types import MinecraftOptions

from exceptions import JavaNotFoundError, LaunchError
from platform_utils import JavaDetector, PlatformUtils


class MinecraftLauncher:
    """Handles launching Minecraft with the specified configuration."""

    def __init__(self, minecraft_dir: str, config: dict[str, Any]):
        self.minecraft_dir = minecraft_dir
        self.config = config

    def launch(self, version: str, login_data: dict[str, Any]) -> None:
        """Launch Minecraft with the specified version and login data."""
        try:
            # Validate and potentially auto-detect Java executable
            self._ensure_java_executable()
            
            # Build launch options
            options = self._build_launch_options(version, login_data)

            # Get launch command
            command = mcl.command.get_minecraft_command(version, self.minecraft_dir, options)

            # Change to Minecraft directory
            os.chdir(self.minecraft_dir)

            print("Launching Minecraft...")

            # Launch based on configuration
            if self.config["launch"].get("close_launcher", False):
                self._launch_detached(command)
            else:
                self._launch_blocking(command)

        except FileNotFoundError as e:
            java_path = self.config["java"]["executable_path"]
            raise JavaNotFoundError(
                f"Java executable not found: {java_path}. "
                "Please check your Java installation or update the executable_path in config.json"
            ) from e
        except Exception as e:
            raise LaunchError(f"Failed to launch Minecraft: {e}") from e
    
    def _ensure_java_executable(self) -> None:
        """Ensure Java executable is valid, auto-detect if necessary."""
        java_path = self.config["java"]["executable_path"]
        
        # Check if Java path needs auto-detection
        if not java_path or java_path == "auto":
            print("Java executable not configured, auto-detecting...")
            java_path = JavaDetector.detect_java_executable()
            self.config["java"]["executable_path"] = java_path
            print(f"Auto-detected Java: {java_path}")
            return
        
        # Verify the configured Java path is valid
        if not JavaDetector._is_valid_java(java_path):
            print(f"Configured Java path is invalid: {java_path}")
            print("Auto-detecting a working Java installation...")
            java_path = JavaDetector.detect_java_executable()
            self.config["java"]["executable_path"] = java_path
            print(f"Auto-detected Java: {java_path}")

    def _build_launch_options(self, version: str, login_data: dict[str, Any]) -> MinecraftOptions:
        """Build launch options from configuration and login data."""
        java_config = self.config["java"]
        launch_config = self.config.get("launch", {})

        # Build JVM arguments
        jvm_args = self._build_jvm_arguments(version, java_config, launch_config)

        options: MinecraftOptions = {
            "username": login_data["name"],
            "uuid": login_data["id"],
            "token": login_data["access_token"],
            "executablePath": java_config["executable_path"],
            "defaultExecutablePath": java_config["executable_path"],
            "jvmArguments": jvm_args,
            "launcherName": "QuickMC",
            "launcherVersion": "1.4",
            "gameDirectory": self.minecraft_dir
        }

        return options

    def _build_jvm_arguments(self, version: str, java_config: dict[str, Any], launch_config: dict[str, Any]) -> list[str]:
        """Build JVM arguments from configuration."""
        jvm_args = [
            f"-Xms{java_config['memory']['min']}",
            f"-Xmx{java_config['memory']['max']}"
        ]

        # Add configured JVM arguments
        jvm_args.extend(java_config["jvm_arguments"])

        # Add startup optimizations
        if launch_config.get("preload_natives", True):
            natives_path = os.path.join(self.minecraft_dir, "versions", version, "natives")
            jvm_args.extend([
                f"-Djava.library.path={natives_path}",
                "-Dfile.encoding=UTF-8"
            ])

        return jvm_args

    def _systemd_command(self, command: list[str], *, blocking: bool) -> list[str]:
        systemd_command = [
            "systemd-run",
            "--user",
            "--scope",
            "--slice=app.slice",
            "-p",
            "MemoryHigh=infinity"
        ]

        if not blocking:
            systemd_command.append("--no-block")

        return [*systemd_command, "--", *command]


    def _launch_detached(self, command: list[str]) -> None:
        """Launch Minecraft in background and exit launcher immediately."""
        system = PlatformUtils.get_system()

        if system == "windows":
            subprocess.Popen(
                command,
                creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        else:
            subprocess.Popen(
                self._systemd_command(command, blocking=False),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )


    def _launch_blocking(self, command: list[str]) -> None:
        """Launch Minecraft and wait for it to complete."""
        system = PlatformUtils.get_system()

        if system == "windows":
            creation_flags = getattr(subprocess, "CREATE_NEW_CONSOLE", 0) if sys.stdout.isatty() else 0
            subprocess.run(command, check=False, creationflags=creation_flags)
        else:
            subprocess.run(
                self._systemd_command(command, blocking=True),
                check=False
            )