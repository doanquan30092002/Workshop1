import argparse
import os
import re
import sys
from pathlib import Path

from openai import APIConnectionError, APIStatusError, APITimeoutError, AzureOpenAI, OpenAI


DEFAULT_KEY_FILE = Path(r"D:\AIA06_AI\key.txt")


def read_key_file_config(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}

    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return {}

    config: dict[str, str] = {}
    for line in raw.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        normalized = key.strip().lower().replace(" ", "_")
        value = value.strip().strip('"').strip("'")
        if normalized in {"api_key", "key"} and value:
            config["api_key"] = value
        elif normalized in {"host", "base_url", "endpoint"} and value:
            config["base_url"] = value
        elif normalized in {"model", "models", "deployment", "deployment_name"} and value:
            config["model"] = value

    if "api_key" not in config:
        match = re.search(r'api_key\s*=\s*["\']([^"\']+)["\']', raw, re.IGNORECASE)
        if match:
            config["api_key"] = match.group(1).strip()

    if "base_url" not in config:
        match = re.search(r'base_url\s*=\s*["\']([^"\']+)["\']', raw, re.IGNORECASE)
        if match:
            config["base_url"] = match.group(1).strip()

    if "api_key" not in config and "\n" not in raw and "\r" not in raw:
        config["api_key"] = raw

    return config


def read_secret(path: Path) -> str | None:
    return read_key_file_config(path).get("api_key")


def read_input_text(args: argparse.Namespace) -> str:
    if args.text:
        return args.text.strip()

    if args.file:
        input_path = Path(args.file)
        if input_path.suffix.lower() != ".txt":
            raise ValueError("Chi ho tro file .txt.")
        if not input_path.exists():
            raise ValueError(f"Khong tim thay file: {input_path}")

        content = input_path.read_text(encoding="utf-8").strip()
        if not content:
            raise ValueError("Noi dung file rong.")
        return content

    print("Nhap noi dung can phan tich. Nhan Enter them mot lan nua de gui:")
    lines: list[str] = []
    while True:
        line = input()
        if not line.strip() and lines:
            break
        lines.append(line)

    content = "\n".join(lines).strip()
    if not content:
        raise ValueError("Noi dung rong.")
    return content


def build_prompt(content: str, target_language: str, exercise_count: int) -> str:
    return f"""
Ban la tro ly hoc ngoai ngu. Hay phan tich noi dung duoi day cho nguoi hoc Viet Nam.

Yeu cau tra loi bang tieng Viet, ro rang va co cau truc:
1. Ban dich sang {target_language}
2. Tom tat ngan gon
3. Tu vung/cum tu kho: giai thich nghia, cach dung, vi du ngan
4. Ngu phap quan trong: chi ra cau truc va giai thich de hieu
5. Bai tap luyen tap: tao {exercise_count} cau hoi kem dap an

Noi dung:
\"\"\"{content}\"\"\"
""".strip()


def get_client_and_model() -> tuple[object, str]:
    key_file_config = read_key_file_config(DEFAULT_KEY_FILE)
    azure_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    azure_api_key = os.getenv("AZURE_OPENAI_API_KEY") or key_file_config.get("api_key")

    if azure_endpoint and azure_deployment:
        client = AzureOpenAI(
            api_key=azure_api_key,
            azure_endpoint=azure_endpoint,
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21"),
        )
        return client, azure_deployment

    openai_api_key = os.getenv("OPENAI_API_KEY") or key_file_config.get("api_key")
    if not openai_api_key:
        raise ValueError(
            "Thieu API key. Hay dat OPENAI_API_KEY/AZURE_OPENAI_API_KEY "
            "hoac tao file D:\\AIA06_AI\\key.txt."
        )

    base_url = os.getenv("OPENAI_BASE_URL") or key_file_config.get("base_url")
    model = os.getenv("OPENAI_MODEL") or key_file_config.get("model") or "gpt-4o-mini"
    client = OpenAI(api_key=openai_api_key, base_url=base_url)
    return client, model


def call_ai(prompt: str, timeout_seconds: float) -> str:
    client, model = get_client_and_model()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Ban la tro ly hoc ngon ngu chinh xac, ngan gon va thuc te.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
        timeout=timeout_seconds,
    )
    return response.choices[0].message.content or ""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="AI-Powered Language Learning Assistant"
    )
    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument("--text", help="Noi dung can phan tich.")
    input_group.add_argument("--file", help="Duong dan file .txt can phan tich.")
    parser.add_argument(
        "--target-language",
        default="tieng Viet",
        help="Ngon ngu dich dau ra. Mac dinh: tieng Viet.",
    )
    parser.add_argument(
        "--exercise-count",
        type=int,
        default=3,
        help="So cau hoi luyen tap can tao. Mac dinh: 3.",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=60,
        help="Timeout API tinh bang giay. Mac dinh: 60.",
    )
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")

    args = parse_args()

    try:
        content = read_input_text(args)
        prompt = build_prompt(content, args.target_language, args.exercise_count)
        result = call_ai(prompt, args.timeout)
    except ValueError as exc:
        print(f"Loi dau vao: {exc}", file=sys.stderr)
        return 2
    except APITimeoutError:
        print("Loi API: request bi timeout.", file=sys.stderr)
        return 3
    except APIConnectionError:
        print("Loi API: khong ket noi duoc toi dich vu.", file=sys.stderr)
        return 3
    except APIStatusError as exc:
        print(f"Loi API: status={exc.status_code}. Kiem tra key, endpoint hoac deployment.", file=sys.stderr)
        return 3

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
