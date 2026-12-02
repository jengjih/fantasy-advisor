"""兩個聯盟我方球員（含 IL）＋對手的近況：最近一天 box score、近 5 場平均 vs 季平均。

    uv run python recent.py            # 我方兩個聯盟
    uv run python recent.py --opp      # 連本週對手一起
    uv run python recent.py --days 14  # 往回找幾天（預設 14）

推薦「放誰」之前一定要先跑：近 5 場比季平均高很多（🔥）的人不能只看季平均就釋出。
"""

import argparse
import os
import unicodedata
import warnings
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

warnings.filterwarnings("ignore")
os.environ.setdefault("NBA_SOURCE", "snapshot")

from fantasy_advisor import state as ss
from fantasy_advisor.analysis import find_player
from fantasy_advisor.nba_data import ESPN, _get_json, load_all
from fantasy_advisor.leagues import LEAGUES


def _n(s: str) -> str:
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def _split(v: str) -> tuple[int, int]:
    a, b = v.split("-")
    return int(a), int(b)


def collect(names: set[str], days: int) -> dict[str, list[tuple[date, dict]]]:
    """回傳 {正規化名字: [(美東日期, 該場數據), …]}，新的在前。"""
    want = {_n(x) for x in names}
    out: dict[str, list] = {k: [] for k in want}
    et_today = datetime.now(ZoneInfo("America/New_York")).date()
    for i in range(0, days + 1):
        d = et_today - timedelta(days=i)
        for e in _get_json(f"{ESPN}/scoreboard", {"dates": f"{d:%Y%m%d}", "limit": 100}).get("events", []):
            if e["status"]["type"]["state"] != "post":
                continue
            s = _get_json(f"{ESPN}/summary", {"event": e["id"]})
            for t in s.get("boxscore", {}).get("players", []):
                st = t["statistics"][0]
                for a in st["athletes"]:
                    k = _n(a["athlete"]["displayName"])
                    if k in out and a.get("stats") and a["stats"][0] not in ("0", "--", ""):
                        out[k].append((d, dict(zip(st["labels"], a["stats"]))))
    return out


def line(name: str, games: list, season) -> str:
    if not games:
        return f"  {name:24s} 近 {14} 天沒出賽"
    last_d, last = games[0]
    g = [x for _, x in games[:5]]
    avg = lambda c: sum(float(x[c]) for x in g) / len(g)
    fm, fa = map(sum, zip(*[_split(x["FG"]) for x in g]))
    tm, ta = map(sum, zip(*[_split(x["3PT"]) for x in g]))
    pts = avg("PTS")
    base = season["PTS"] if season is not None else pts
    tag = "🔥" if pts - base >= 4 else ("🥶" if pts - base <= -4 else "  ")
    return (f"{tag}{name:24s} 最近 {last_d:%m/%d}：{last['PTS']}分 {last['FG']} 三分{last['3PT']} {last['REB']}板 {last['AST']}助 "
            f"{last['STL']}抄 {last['BLK']}阻 {last['TO']}失 ｜ 近{len(g)}場 {pts:.1f}分(季{base:.1f}) "
            f"{avg('REB'):.1f}板 {avg('AST'):.1f}助 {avg('STL'):.1f}抄 {avg('BLK'):.1f}阻 FG {fm}/{fa}={fm / max(fa, 1):.0%} 三分 {tm}/{ta}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--opp", action="store_true", help="連本週對手一起列")
    p.add_argument("--days", type=int, default=14)
    args = p.parse_args()
    _, players, _, _ = load_all()
    st = ss.load()
    groups = []
    for label in LEAGUES:
        groups.append((f"【{LEAGUES[label]['name']}】我方", st[label]["roster"] + st[label]["il"]))
        if args.opp and st[label].get("opponent_roster"):
            o = st[label]["opponent_roster"]
            groups.append((f"【{LEAGUES[label]['name']}】對手 {o['opponent']}", o["roster"]))
    games = collect({n for _, ns in groups for n in ns}, args.days)
    for title, ns in groups:
        print(title)
        for n in ns:
            print(line(n, games.get(_n(n), []), find_player(players, n)))


if __name__ == "__main__":
    main()
