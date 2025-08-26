import sys
import argparse
from pathlib import Path
from terminal_nexus.core.orchestrator import Orchestrator
from terminal_nexus.utils.config_manager import ConfigManager


def main(argv=None):
    parser = argparse.ArgumentParser(prog="terminal-nexus")
    parser.add_argument("-c", "--config", default="config/nexus_config.yaml")
    parser.add_argument("--profile", default=None)
    parser.add_argument("--shell", action="store_true", help="Start interactive shell")
    args = parser.parse_args(argv)

    cfg = ConfigManager.load(args.config, profile=args.profile)
    orch = Orchestrator(cfg)

    if args.shell:
        orch.start_shell()
    else:
        print("Terminal Nexus initialized. Use --shell to start interactive mode.")


if __name__ == "__main__":
    main()
