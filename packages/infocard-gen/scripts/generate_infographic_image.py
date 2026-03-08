#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "google-genai>=1.0.0",
#     "pillow>=10.0.0",
# ]
# ///
from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import textwrap
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class TextDensityProfile:
    name: str
    max_words_total: int
    max_words_per_block: int
    max_blocks: int


TEXT_DENSITY = {
    "strict": TextDensityProfile("strict", max_words_total=45, max_words_per_block=8, max_blocks=6),
    "balanced": TextDensityProfile("balanced", max_words_total=80, max_words_per_block=12, max_blocks=8),
    "rich": TextDensityProfile("rich", max_words_total=130, max_words_per_block=16, max_blocks=10),
}


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8").strip()


def _resolve_api_key(env_name: str) -> str:
    env_candidates = [env_name, "GOOGLE_API_KEY", "GEMINI_API_KEY"]
    for key_name in env_candidates:
        value = os.getenv(key_name, "").strip()
        if value:
            return value
    joined = ", ".join(env_candidates)
    raise SystemExit(f"Missing API key. Set one of: {joined}")


def _build_prompt(
    *,
    spec_text: str,
    profile: TextDensityProfile,
    language: str,
    style: str,
    image_size: str,
    revision_goal: str,
) -> str:
    revision_block = ""
    if revision_goal.strip():
        revision_block = textwrap.dedent(
            f"""
            Revision goal:
            {revision_goal.strip()}
            """
        ).strip()

    return textwrap.dedent(
        f"""
        You are a senior policy infographic designer.
        Generate a single high-quality infographic image.

        Hard constraints:
        - Language: {language}
        - Style direction: {style}
        - Size target: {image_size}
        - Keep text minimal and decision-focused.
        - Maximum visible words: {profile.max_words_total}
        - Maximum words per text block: {profile.max_words_per_block}
        - Maximum text blocks: {profile.max_blocks}
        - Prioritize hierarchy and whitespace over dense copy.
        - If content is too dense, drop lower-priority text instead of shrinking font.
        - Avoid tiny footnotes and long paragraphs.
        - Do not invent facts, numbers, or sources.
        - Keep typography clean and readable.
        - Ensure high contrast for projection and print.

        Content source spec:
        {spec_text}

        {revision_block}
        """
    ).strip()


def _iter_response_parts(response: object) -> Iterable[object]:
    direct_parts = getattr(response, "parts", None)
    if direct_parts:
        for part in direct_parts:
            yield part

    candidates = getattr(response, "candidates", None)
    if candidates:
        for candidate in candidates:
            content = getattr(candidate, "content", None)
            parts = getattr(content, "parts", None) if content is not None else None
            if parts:
                for part in parts:
                    yield part


def _extract_image_bytes(response: object) -> tuple[bytes, str, list[str]]:
    text_chunks: list[str] = []
    for part in _iter_response_parts(response):
        text_value = getattr(part, "text", None)
        if text_value:
            text_chunks.append(str(text_value).strip())

        inline_data = getattr(part, "inline_data", None)
        if inline_data is None:
            continue
        payload = getattr(inline_data, "data", None)
        if payload is None:
            continue

        if isinstance(payload, str):
            payload_bytes = base64.b64decode(payload)
        else:
            payload_bytes = bytes(payload)

        mime_type = str(getattr(inline_data, "mime_type", "application/octet-stream"))
        return payload_bytes, mime_type, text_chunks

    raise RuntimeError("No image payload found in model response.")


def _save_png_bytes(image_bytes: bytes, output_png: Path) -> None:
    from io import BytesIO
    from PIL import Image as PILImage

    output_png.parent.mkdir(parents=True, exist_ok=True)
    image = PILImage.open(BytesIO(image_bytes))
    if image.mode == "RGBA":
        background = PILImage.new("RGB", image.size, (255, 255, 255))
        background.paste(image, mask=image.split()[3])
        background.save(output_png, "PNG")
        return
    if image.mode != "RGB":
        image = image.convert("RGB")
    image.save(output_png, "PNG")


def _append_run_log(
    *,
    run_log: Path | None,
    output_png: Path,
    model: str,
    image_size: str,
    text_density: str,
    spec_file: Path,
    revision_goal: str,
    input_image: Path | None,
    notes: list[str],
) -> None:
    if run_log is None:
        return
    run_log.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "output_png": str(output_png.resolve()),
        "model": model,
        "image_size": image_size,
        "text_density": text_density,
        "spec_file": str(spec_file.resolve()),
        "input_image": str(input_image.resolve()) if input_image else None,
        "revision_goal": revision_goal.strip() or None,
        "notes": [note for note in notes if note],
    }
    with run_log.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate infographic PNG using Nano Banana Pro via Google GenAI."
    )
    parser.add_argument("--spec-file", type=Path, required=True, help="Detailed markdown or text spec.")
    parser.add_argument("--output-png", type=Path, required=True, help="Output PNG path.")
    parser.add_argument(
        "--model",
        default=os.getenv("NANO_BANANA_PRO_MODEL", "gemini-3-pro-image-preview"),
        help="Model name. Defaults to NANO_BANANA_PRO_MODEL, then gemini-3-pro-image-preview.",
    )
    parser.add_argument(
        "--text-density",
        choices=["strict", "balanced", "rich"],
        default="strict",
        help="Text budget profile. Default: strict.",
    )
    parser.add_argument(
        "--image-size",
        choices=["1K", "2K", "4K"],
        default="2K",
        help="Target image size. Default: 2K.",
    )
    parser.add_argument("--language", default="Spanish", help="Primary language for visible text.")
    parser.add_argument(
        "--style",
        default="clean, policy-grade, high-contrast infographic with strong hierarchy",
        help="Visual direction.",
    )
    parser.add_argument("--api-key-env", default="GOOGLE_API_KEY", help="API key env var.")
    parser.add_argument("--input-image", type=Path, help="Optional prior image for targeted edits.")
    parser.add_argument(
        "--revision-goal",
        default="",
        help="One focused revision instruction when editing an existing image.",
    )
    parser.add_argument("--temperature", type=float, default=0.2, help="Sampling temperature.")
    parser.add_argument(
        "--run-log",
        type=Path,
        help="Optional JSONL log path for generation metadata.",
    )
    parser.add_argument("--dry-run-prompt", action="store_true", help="Print prompt and exit.")
    args = parser.parse_args()

    if not args.spec_file.exists():
        raise SystemExit(f"Spec file does not exist: {args.spec_file}")
    spec_text = _read_text(args.spec_file)
    if not spec_text:
        raise SystemExit("Spec file is empty.")

    profile = TEXT_DENSITY[args.text_density]
    prompt = _build_prompt(
        spec_text=spec_text,
        profile=profile,
        language=args.language,
        style=args.style,
        image_size=args.image_size,
        revision_goal=args.revision_goal,
    )

    if args.dry_run_prompt:
        print(prompt)
        return 0

    api_key = _resolve_api_key(args.api_key_env)
    try:
        from google import genai  # type: ignore
        from google.genai import types  # type: ignore
    except ImportError as exc:
        raise SystemExit("Missing dependency google-genai. Install with: pip install google-genai") from exc

    client = genai.Client(api_key=api_key)
    contents: object = prompt
    if args.input_image:
        if not args.input_image.exists():
            raise SystemExit(f"Input image does not exist: {args.input_image}")
        try:
            from PIL import Image as PILImage
        except ImportError as exc:
            raise SystemExit("Missing dependency pillow. Install with: pip install pillow") from exc
        input_img = PILImage.open(args.input_image)
        contents = [input_img, prompt]

    response = client.models.generate_content(
        model=args.model,
        contents=contents,
        config=types.GenerateContentConfig(
            temperature=args.temperature,
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(image_size=args.image_size),
        ),
    )

    image_bytes, mime_type, notes = _extract_image_bytes(response)
    _save_png_bytes(image_bytes, args.output_png)
    _append_run_log(
        run_log=args.run_log,
        output_png=args.output_png,
        model=args.model,
        image_size=args.image_size,
        text_density=args.text_density,
        spec_file=args.spec_file,
        revision_goal=args.revision_goal,
        input_image=args.input_image,
        notes=notes,
    )

    print(f"model={args.model}")
    print(f"mime_type={mime_type}")
    print(f"wrote_png={args.output_png.resolve()}")
    if args.run_log:
        print(f"appended_run_log={args.run_log.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
