#!/usr/bin/env python3
"""배출가스 인증 정보 조회 — 배출가스 인증번호로 차명·제작사·연료·배기량·기준을 조회하고 인증 이력 건수를 확인합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
