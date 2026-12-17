"""Small, non-interactive WorldQuant BRAIN client (Python 3.10+)."""
from __future__ import annotations

import argparse
import json
import math
import os
import shlex
import sys
import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit

import requests

BASE = "https://api.worldquantbrain.com"
SUBMISSION_PAUSE = Path(__file__).resolve().parents[1] / "private/submissions_paused"
DEFAULT_SETTINGS = {
    "instrumentType": "EQUITY", "region": "USA", "universe": "TOP3000",
    "delay": 1, "decay": 10, "neutralization": "SUBINDUSTRY",
    "truncation": 0.08, "pasteurization": "ON", "unitHandling": "VERIFY",
    "nanHandling": "OFF", "language": "FASTEXPR", "visualization": False,
}


class BrainError(RuntimeError):
    pass


def retry_seconds(value: str | None, default: float = 3) -> float:
    if value is None:
        return default
    try:
        seconds = float(value)
    except ValueError:
        try:
            seconds = (parsedate_to_datetime(value) - datetime.now(timezone.utc)).total_seconds()
        except (ValueError, TypeError, OverflowError):
            return default
    return max(0, seconds) if math.isfinite(seconds) else default


class BrainClient:
    def __init__(self, email: str, password: str, *, session=None, timeout=1800,
                 event=None, clock=time.monotonic, sleep=time.sleep, submission_allowlist=()):
        if not email or not password:
            raise BrainError("请设置 WQ_BRAIN_USERNAME 和 WQ_BRAIN_PASSWORD")
        self.session = session if session is not None else requests.Session()
        self.session.auth = (email, password)
        self.timeout, self.event = timeout, event or (lambda record: None)
        self.clock, self.sleep = clock, sleep
        self.submission_allowlist = frozenset(submission_allowlist)

    def _url(self, path):
        url = urljoin(BASE + "/", path)
        parts = urlsplit(url)
        if parts.scheme != "https" or parts.netloc != urlsplit(BASE).netloc:
            raise BrainError("拒绝向非 BRAIN API 地址发送认证信息")
        return url

    def _pause(self, seconds, deadline):
        remaining = deadline - self.clock()
        if remaining <= 0:
            raise BrainError("等待超时；请通过已记录的任务地址或 Alpha ID 恢复查询")
        self.sleep(min(max(seconds, 0.2), remaining))

    def _request(self, method, path, *, deadline=None, **kwargs):
        url = self._url(path)
        if method.upper() == 'POST' and urlsplit(url).path.rstrip('/').endswith('/submit') and SUBMISSION_PAUSE.exists() and urlsplit(url).path not in {f'/alphas/{quote(aid, safe="")}/submit' for aid in self.submission_allowlist}:
            raise BrainError('用户已暂停正式提交；仅允许回测和查询')
        deadline = deadline if deadline is not None else self.clock() + self.timeout
        for attempt in range(5):
            remaining = deadline - self.clock()
            if remaining <= 0:
                raise BrainError("操作超时；不要直接重复创建或提交任务，请先查询原任务")
            try:
                response = self.session.request(
                    method, url, timeout=(min(10, remaining), min(60, remaining)),
                    allow_redirects=False, **kwargs,
                )
            except (requests.ConnectionError, requests.Timeout) as exc:
                if method != "GET":
                    raise BrainError("写入请求连接失败，服务端是否接受未知；未自动重试，请先在 BRAIN 核查") from exc
                if attempt == 4:
                    raise BrainError("读取请求连续失败") from exc
                self._pause(2 ** attempt, deadline)
                continue
            status = response.status_code
            if status == 403 and urlsplit(url).path.endswith('/submit'):
                raise BrainError(f"提交被平台拒绝：{response.text[:4000]}")
            if status in (401, 403):
                raise BrainError("认证失效、权限不足或需要额外验证；请完成 BRAIN 官方验证后重新运行")
            # Explicit rejection (429) can be retried; ambiguous POST 5xx cannot.
            if status == 429 or (method == "GET" and status >= 500):
                if attempt == 4:
                    raise BrainError(f"HTTP {status}：重试次数耗尽")
                self._pause(retry_seconds(response.headers.get("Retry-After"), 2 ** attempt), deadline)
                continue
            if not 200 <= status < 300:
                raise BrainError(f"HTTP {status}: {response.text[:500]}")
            return response
        raise BrainError("请求失败")

    @staticmethod
    def _json(response):
        try:
            data = response.json()
        except ValueError as exc:
            raise BrainError("接口未返回有效 JSON") from exc
        if not isinstance(data, dict):
            raise BrainError("接口返回了非对象 JSON")
        return data

    def login(self):
        response = self._request("POST", "/authentication")
        if response.status_code != 201:
            raise BrainError("认证尚未完成，请检查账户是否需要额外验证")

    def get_alpha(self, alpha_id, *, deadline=None):
        return self._json(self._request("GET", f"/alphas/{quote(alpha_id, safe='')}", deadline=deadline))

    def simulate(self, expression, settings=None):
        if not expression.strip():
            raise BrainError("Alpha 表达式不能为空")
        payload = {"type": "REGULAR", "settings": {**DEFAULT_SETTINGS, **(settings or {})}, "regular": expression}
        response = self._request("POST", "/simulations", json=payload)
        location = response.headers.get("Location")
        if not location:
            raise BrainError("回测响应缺少 Location，未自动重发；请先在 BRAIN 核查")
        location = self._url(location)
        self.event({"event": "simulation_created", "progress_url": location, "payload": payload})
        return self.wait_simulation(location)

    def wait_simulation(self, location):
        deadline = self.clock() + self.timeout
        while True:
            response = self._request("GET", location, deadline=deadline)
            data = self._json(response) if response.content.strip() else {}
            if data.get("status") in {"ERROR", "FAILED", "CANCELLED"}:
                raise BrainError(f"回测失败：{json.dumps(data, ensure_ascii=False)}")
            if data.get("alpha"):
                alpha = self.get_alpha(data["alpha"], deadline=deadline)
                self.event({"event": "simulation_complete", "alpha": alpha})
                return alpha
            if data.get("status") == "COMPLETE":
                raise BrainError("回测返回 COMPLETE 但缺少 Alpha ID")
            self._pause(retry_seconds(response.headers.get("Retry-After")), deadline)

    def submit(self, alpha_id):
        alpha = self.get_alpha(alpha_id)
        if alpha.get("status") == "ACTIVE":
            return alpha
        checks = (alpha.get("is") or {}).get("checks") or []
        failures = [c.get("name") for c in checks if c.get("result") == "FAIL"]
        if failures:
            raise BrainError(f"已有失败检查，未提交：{failures}")
        if not checks:
            raise BrainError("缺少回测检查结果，未提交")
        path = f"/alphas/{quote(alpha_id, safe='')}/submit"
        self.event({"event": "submission_requested", "alpha_id": alpha_id})
        self._request("POST", path)
        self.event({"event": "submission_accepted", "alpha_id": alpha_id})
        return self.wait_submission(alpha_id)

    def wait_submission(self, alpha_id):
        deadline = self.clock() + self.timeout
        path = f"/alphas/{quote(alpha_id, safe='')}/submit"
        while True:
            # Poll the submission endpoint as well as the actual Alpha status.
            response = self._request("GET", path, deadline=deadline)
            data = self._json(response) if response.content.strip() else {}
            alpha = self.get_alpha(alpha_id, deadline=deadline)
            if alpha.get("status") == "ACTIVE":
                self.event({"event": "submission_active", "alpha": alpha})
                return alpha
            checks = list((alpha.get("is") or {}).get("checks") or [])
            checks.extend(data.get("checks") or [])
            failed = [c.get("name") for c in checks if c.get("result") == "FAIL"]
            if failed or data.get("status") in {"ERROR", "FAILED", "REJECTED"}:
                raise BrainError(f"提交未通过：{failed or data}")
            self._pause(retry_seconds(response.headers.get("Retry-After")), deadline)


def main():
    env_file = Path(__file__).resolve().parents[1] / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            key, separator, value = line.partition("=")
            key = key.strip()
            if separator and key in {"WQ_BRAIN_USERNAME", "WQ_BRAIN_PASSWORD"}:
                # Literal values only: no shell execution or variable expansion.
                values = shlex.split(value, comments=True)
                if len(values) == 1:
                    os.environ.setdefault(key, values[0])
    parser = argparse.ArgumentParser(description="BRAIN 回测和正式提交（无交互）")
    parser.add_argument("--timeout", type=float, default=1800, help="单个轮询阶段超时秒数")
    parser.add_argument("--log", default="private/brain_events.jsonl")
    commands = parser.add_subparsers(dest="command", required=True)
    sim = commands.add_parser("simulate", help="创建回测")
    expr = sim.add_mutually_exclusive_group(required=True)
    expr.add_argument("--expression")
    expr.add_argument("--expression-file")
    sim.add_argument("--settings", help="JSON 设置覆盖文件")
    sim.add_argument("--submit", action="store_true", help="回测完成后正式提交")
    for name in ("submit", "status", "wait-submit"):
        commands.add_parser(name).add_argument("alpha_id")
    commands.add_parser("resume").add_argument("progress_url")
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout 必须为有限正数")

    def log(record):
        path = Path(args.log)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as file:
            file.write(json.dumps({"time": datetime.now(timezone.utc).isoformat(), **record}, ensure_ascii=False) + "\n")
        if record.get("progress_url"):
            print("回测地址：", record["progress_url"], flush=True)

    try:
        client = BrainClient(os.getenv("WQ_BRAIN_USERNAME"), os.getenv("WQ_BRAIN_PASSWORD"), timeout=args.timeout, event=log)
        client.login()
        if args.command == "simulate":
            expression = Path(args.expression_file).read_text(encoding="utf-8") if args.expression_file else args.expression
            settings = json.loads(Path(args.settings).read_text(encoding="utf-8")) if args.settings else {}
            if not isinstance(settings, dict):
                raise BrainError("settings 必须是 JSON 对象")
            alpha = client.simulate(expression, settings)
            if args.submit:
                alpha = client.submit(alpha["id"])
        elif args.command == "resume":
            alpha = client.wait_simulation(args.progress_url)
        elif args.command == "wait-submit":
            alpha = client.wait_submission(args.alpha_id)
        elif args.command == "submit":
            alpha = client.submit(args.alpha_id)
        else:
            alpha = client.get_alpha(args.alpha_id)
        print(json.dumps(alpha, ensure_ascii=False, indent=2))
        return 0
    except (BrainError, OSError, ValueError, KeyError) as exc:
        print(f"错误：{exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
