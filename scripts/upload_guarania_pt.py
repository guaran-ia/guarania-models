#!/usr/bin/env python3
"""Upload the GuaranIA-PT adapter and model card to Hugging Face.

Pass the local model directory and a selection ("all", "model", or one
allowlisted filename). By default this script only checks and prints the
files that would be uploaded. Pass --upload to commit them to guaran-ia/guarania-pt.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shlex
import sys

from huggingface_hub import HfApi
from huggingface_hub.utils import HfHubHTTPError


REPO_ID = "guaran-ia/guarania-pt"
REPO_ROOT = Path(__file__).resolve().parents[1]

# Explicit allowlist: training logs, checkpoints, and evaluation artifacts in
# the output directory are intentionally excluded.
UPLOAD_FILES = (
    "README.md",
    "LICENSE",
    "NOTICE",
    "adapter_config.json",
    "adapter_model.safetensors",
    "chat_template.jinja",
    "processor_config.json",
    "tokenizer.json",
    "tokenizer_config.json",
)
MODEL_FILES = UPLOAD_FILES[3:]


def read_hf_token() -> str | None:
    """Read HF_TOKEN from the repository .env, falling back to the environment."""
    env_file = REPO_ROOT / ".env"
    values: dict[str, str] = {}

    if env_file.is_file():
        for line_number, raw_line in enumerate(env_file.read_text().splitlines(), start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export "):].lstrip()
            key, separator, raw_value = line.partition("=")
            if not separator:
                continue
            key = key.strip()
            if key not in {"HF_TOKEN", "HUGGINGFACEHUB_API_TOKEN"}:
                continue
            try:
                parsed = shlex.split(raw_value, comments=True, posix=True)
            except ValueError as exc:
                raise ValueError(f"Invalid quoting in {env_file} on line {line_number}.") from exc
            values[key] = parsed[0] if parsed else ""

    token = values.get("HF_TOKEN") or values.get("HUGGINGFACEHUB_API_TOKEN")
    return token or os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACEHUB_API_TOKEN")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "model_dir",
        type=Path,
        help="Local directory containing the adapter and model card files.",
    )
    parser.add_argument(
        "selection",
        choices=("all", "model", *UPLOAD_FILES),
        help='Upload all allowlisted files, model files only, or one filename.',
    )
    parser.add_argument(
        "--upload",
        action="store_true",
        help="Upload and commit the allowlisted files. Without this flag, only preview.",
    )
    parser.add_argument(
        "--commit-message",
        default="Upload GuaranIA-PT Gemma 4 12B LoRA adapter",
        help="Commit message for the Hub upload.",
    )
    args = parser.parse_args()
    model_dir = args.model_dir.expanduser().resolve()
    selected_files = (
        UPLOAD_FILES
        if args.selection == "all"
        else MODEL_FILES
        if args.selection == "model"
        else (args.selection,)
    )

    if not model_dir.is_dir():
        print(f"Model directory not found: {model_dir}", file=sys.stderr)
        return 1

    missing = [name for name in selected_files if not (model_dir / name).is_file()]
    empty = [name for name in selected_files if (model_dir / name).is_file() and (model_dir / name).stat().st_size == 0]
    if missing or empty:
        if missing:
            print(f"Missing required files: {', '.join(missing)}", file=sys.stderr)
        if empty:
            print(f"Empty required files: {', '.join(empty)}", file=sys.stderr)
        return 1

    print(f"Repository: {REPO_ID}")
    print(f"Local folder: {model_dir}")
    print(f"Selection: {args.selection}")
    print("Files to upload:")
    for name in selected_files:
        size = (model_dir / name).stat().st_size
        print(f"  {name} ({size:,} bytes)")

    if not args.upload:
        print("\nPreview only. Pass --upload to publish these files.")
        return 0

    try:
        token = read_hf_token()
    except (OSError, ValueError) as exc:
        print(f"Could not read the Hugging Face token: {exc}", file=sys.stderr)
        return 1
    if not token:
        print(
            f"No HF token found. Add HF_TOKEN=... to {REPO_ROOT / '.env'} "
            "or set HF_TOKEN in the environment.",
            file=sys.stderr,
        )
        return 1

    api = HfApi(token=token)
    try:
        identity = api.whoami(token=token)
        api.repo_info(repo_id=REPO_ID, repo_type="model", token=token)
        commit = api.upload_folder(
            repo_id=REPO_ID,
            repo_type="model",
            folder_path=str(model_dir),
            allow_patterns=list(selected_files),
            commit_message=args.commit_message,
            token=token,
        )
    except HfHubHTTPError as exc:
        print(
            "Hugging Face request failed. Check that the repository exists and "
            "the token in .env is valid and has write permission for it. "
            "Token permissions must be configured on Hugging Face; this script cannot grant them.\n"
            f"Details: {exc}",
            file=sys.stderr,
        )
        return 1
    except Exception as exc:  # Includes missing/invalid locally saved credentials.
        print(f"Upload failed: {exc}", file=sys.stderr)
        return 1

    username = identity.get("name", "authenticated user") if isinstance(identity, dict) else "authenticated user"
    print(f"Uploaded by {username}: {commit.commit_url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
