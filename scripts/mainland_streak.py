"""Informational count of consecutive completed Beijing days. Never promotes rules."""
from datetime import datetime, timedelta, timezone
from http.client import HTTPException
import json
import os
import re
import sys
from urllib.request import urlopen

from sources import source_request


BEIJING = timezone(timedelta(hours=8))
WINDOW = 7


def streak(runs, today):
    """The latest scheduled run for each preceding calendar day must have succeeded."""
    if not isinstance(runs, list):
        raise ValueError("Missing run history")
    latest = {}
    for run in runs:
        if not isinstance(run, dict):
            raise ValueError("Invalid run history")
        if run.get("event") != "schedule" or run.get("head_branch") != "main":
            continue
        created = datetime.fromisoformat(run["created_at"])
        if created.tzinfo is None:
            raise ValueError("Missing timezone")
        day = created.astimezone(BEIJING).date()
        if not 1 <= (today - day).days <= WINDOW:
            continue
        # GitHub reruns keep id and created_at; a retry must never add another day.
        order = (created, run["id"], run.get("run_attempt", 1))
        passed = run.get("status") == "completed" and run.get("conclusion") == "success"
        if day not in latest or order > latest[day][0]:
            latest[day] = order, passed
        elif latest[day][0] == order and not passed:
            latest[day] = order, False
    for offset in range(1, WINDOW + 1):
        day = today - timedelta(days=offset)
        if day not in latest or not latest[day][1]:
            return offset - 1
    return WINDOW


def history(repo, workflow="mainland-audit.yml"):
    if not re.fullmatch(r"[a-zA-Z0-9_-]+/[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", repo):
        raise ValueError("Invalid repository")
    if workflow not in {"mainland-audit.yml", "rules.yml", "feeds.yml"}:
        raise ValueError("Unknown job")
    scheduled = "&event=schedule" if workflow == "mainland-audit.yml" else ""
    url = (f"https://api.github.com/repos/{repo}/actions/workflows/{workflow}/runs"
           f"?branch=main{scheduled}&per_page=100")
    with urlopen(source_request(url), timeout=15) as response:
        return json.load(response)["workflow_runs"]


def recent_success(runs, now):
    # Publication can cross midnight or recover via a manual build. Never
    # count an unsuccessful build or a newly retried ancient release as fresh.
    return any(r.get("head_branch") == "main" and r.get("status") == "completed"
               and r.get("conclusion") == "success"
               and timedelta(0) <= now - datetime.fromisoformat(r["created_at"]) <= timedelta(hours=48)
               for r in runs)


def main():
    today = datetime.now(BEIJING).date()
    print("### 中国大陆分流观察期")
    print()
    print(f"北京时间 {today}。今日验证尚未计入，只统计截至昨日的连续成功日。")
    try:
        count = streak(history(os.environ["GITHUB_REPOSITORY"]), today)
    except (OSError, HTTPException, ValueError, KeyError, TypeError, OverflowError):
        print("暂时无法核实历史运行记录。请查看 Actions 历史，继续观察，禁止自动推广。")
        return
    print(f"\n连续成功 **{count}/{WINDOW} 天**。仅计算主分支定时任务，每天以最后一次为准。")
    print("\n已满观察期，可人工复核差异和回退演练结果，仍不自动发布。"
          if count == WINDOW else "\n继续观察，正式规则保持不变。")


if __name__ == "__main__":
    if sys.argv[1:] == ["--require-daily-build"]:
        # Check independent workflow health in addition to tag/digest alignment.
        for workflow in ("rules.yml", "feeds.yml"):
            runs = history(os.environ["GITHUB_REPOSITORY"], workflow)
            if not recent_success(runs, datetime.now(BEIJING)):
                raise SystemExit(f"No successful {workflow} build in 48 hours. Observation cannot count.")
            print(f"Verified recent build of {workflow}")
    else:
        main()
