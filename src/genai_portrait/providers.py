from __future__ import annotations

import base64
from contextlib import ExitStack
import mimetypes
from pathlib import Path
from typing import Any


def edit_openai(api_key: str, model: str, inputs: list[Path], prompt: str, output: Path, size: str) -> None:
    from openai import OpenAI

    client = OpenAI(api_key=api_key)
    with ExitStack() as stack:
        handles = [stack.enter_context(path.open("rb")) for path in inputs]
        result = client.images.edit(
            model=model,
            image=handles,
            prompt=prompt,
            quality="high",
            output_format="png",
            extra_body={"size": size},
        )
    encoded = result.data[0].b64_json
    if not encoded:
        raise RuntimeError("OpenAI returned no image data")
    output.write_bytes(base64.b64decode(encoded))


def edit_gemini(api_key: str, model: str, inputs: list[Path], prompt: str, output: Path, size: str) -> None:
    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    contents: list[Any] = [prompt]
    for path in inputs:
        contents.append(types.Part.from_bytes(data=path.read_bytes(), mime_type=_mime_type(path)))
    response = client.models.generate_content(
        model=model,
        contents=contents,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(
                image_size=_gemini_size(size),
                aspect_ratio=_aspect_ratio(size),
            ),
        ),
    )
    for candidate in response.candidates or []:
        for part in candidate.content.parts or []:
            if part.inline_data and part.inline_data.data:
                output.write_bytes(part.inline_data.data)
                return
    raise RuntimeError("Gemini returned no image data")


def edit_glm(api_key: str, model: str, inputs: list[Path], prompt: str, output: Path, size: str) -> None:
    from dashscope import ImageGeneration

    image_urls = []
    for path in inputs:
        import base64
        with open(path, 'rb') as f:
            b64_data = base64.b64encode(f.read()).decode('utf-8')
            image_urls.append(f"data:image/{path.suffix[1:]};base64,{b64_data}")

    messages = [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
            ] + [{"type": "image_url", "image_url": {"url": url}} for url in image_urls]
        }
    ]

    response = ImageGeneration.call(
        model=model,
        messages=messages,
        api_key=api_key,
    )

    if response.status_code == 200 and response.output.results:
        import urllib.request
        image_url = response.output.results[0].url
        urllib.request.urlretrieve(image_url, output)
    else:
        raise RuntimeError(f"GLM returned error: {response.message}")


def edit_deepseek(api_key: str, model: str, inputs: list[Path], prompt: str, output: Path, size: str) -> None:
    from openai import OpenAI
    import base64

    client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

    image_contents = []
    for path in inputs:
        with open(path, 'rb') as f:
            b64_data = base64.b64encode(f.read()).decode('utf-8')
            suffix = path.suffix.lower().lstrip('.')
            media_type = f"image/{suffix}" if suffix in ['jpeg', 'jpg', 'png', 'gif', 'webp'] else "image/jpeg"
            image_contents.append({
                "type": "image_url",
                "image_url": {"url": f"data:{media_type};base64,{b64_data}"}
            })

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": image_contents + [{"type": "text", "text": prompt}]
            }
        ],
        max_tokens=2048,
    )

    content = response.choices[0].message.content
    if content and "base64" in content:
        import re, base64
        match = re.search(r'base64,([A-Za-z0-9+/=]+)', content)
        if match:
            output.write_bytes(base64.b64decode(match.group(1)))
            return
    raise RuntimeError("Deepseek returned no image data")


def edit_gemma(api_key: str, model: str, inputs: list[Path], prompt: str, output: Path, size: str) -> None:
    from openai import OpenAI
    import base64

    endpoint = api_key if "://" in api_key else f"http://localhost:8000"
    client = OpenAI(api_key="unused", base_url=endpoint)

    image_contents = []
    for path in inputs:
        with open(path, 'rb') as f:
            b64_data = base64.b64encode(f.read()).decode('utf-8')
            suffix = path.suffix.lower().lstrip('.')
            media_type = f"image/{suffix}" if suffix in ['jpeg', 'jpg', 'png', 'gif', 'webp'] else "image/jpeg"
            image_contents.append({
                "type": "image_url",
                "image_url": {"url": f"data:{media_type};base64,{b64_data}"}
            })

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": image_contents + [{"type": "text", "text": prompt}]
            }
        ],
        max_tokens=2048,
    )

    content = response.choices[0].message.content
    if content and "base64" in content:
        import re, base64
        match = re.search(r'base64,([A-Za-z0-9+/=]+)', content)
        if match:
            output.write_bytes(base64.b64decode(match.group(1)))
            return
    raise RuntimeError("Gemma returned no image data")


def _mime_type(path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(path)
    if mime_type not in {"image/jpeg", "image/png", "image/webp"}:
        raise ValueError(f"Unsupported Gemini input image type: {path.suffix or '<none>'}")
    return mime_type


def _gemini_size(size: str) -> str:
    edge = int(size.split("x", maxsplit=1)[0])
    if edge >= 3000:
        return "4K"
    if edge >= 1800:
        return "2K"
    return "1K"


def _aspect_ratio(size: str) -> str:
    width, height = (int(value) for value in size.lower().split("x", maxsplit=1))
    if width <= 0 or height <= 0:
        raise ValueError("Image dimensions must be positive")
    from math import gcd

    divisor = gcd(width, height)
    return f"{width // divisor}:{height // divisor}"
