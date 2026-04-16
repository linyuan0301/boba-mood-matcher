"""
🧋 Boba Mood Matcher — 今天喝什么奶茶？
Single-file CLI powered by Rich.
"""

import random
import datetime
from dataclasses import dataclass, field
from typing import List

from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.table import Table
from rich.panel import Panel
from rich.progress import BarColumn, Progress, TaskID
from rich.text import Text
from rich import box
from rich.columns import Columns
from rich.align import Align
from rich.rule import Rule

# ─────────────────────────────────────────────
#  DATA
# ─────────────────────────────────────────────

@dataclass
class Boba:
    name: str           # 奶茶名
    base: str           # 基底茶
    sugar: str          # 糖度
    ice: str            # 冰量
    toppings: List[str] # 推荐加料
    calories: int       # 热量估算 kcal
    slogan: str         # 一句话 slogan
    tags: List[str]     # 匹配标签: mood_low / mood_high / hot / cold / evening / morning / anytime

BOBA_DB: List[Boba] = [
    Boba(
        name="黑糖珍珠鲜奶",
        base="全脂鲜奶",
        sugar="无糖（黑糖自带甜）",
        ice="少冰",
        toppings=["珍珠", "布丁"],
        calories=380,
        slogan="虎纹拉花，让坏心情无处遁形 🐯",
        tags=["mood_low", "cold", "anytime"],
    ),
    Boba(
        name="泰式奶茶",
        base="斯里兰卡红茶",
        sugar="半糖",
        ice="正常冰",
        toppings=["椰奶", "仙草"],
        calories=320,
        slogan="橙金色的异国情调，一口就逃到曼谷 🌴",
        tags=["mood_low", "hot", "morning"],
    ),
    Boba(
        name="抹茶红豆拿铁",
        base="宇治抹茶",
        sugar="微糖",
        ice="去冰",
        toppings=["红豆", "燕麦奶"],
        calories=290,
        slogan="苦与甜的禅意平衡，温柔陪你到黄昏 🍵",
        tags=["mood_low", "cold", "evening"],
    ),
    Boba(
        name="芋泥波波奶茶",
        base="乌龙茶",
        sugar="七分糖",
        ice="少冰",
        toppings=["芋泥球", "珍珠", "仙草冻"],
        calories=430,
        slogan="紫色梦境，软糯治愈每一个疲惫的灵魂 💜",
        tags=["mood_low", "anytime"],
    ),
    Boba(
        name="草莓摇摇奶昔",
        base="草莓果泥 + 奶盖",
        sugar="全糖",
        ice="多冰",
        toppings=["草莓冻", "彩虹果冻"],
        calories=460,
        slogan="粉红炸弹！今天就该这么甜 🍓",
        tags=["mood_high", "hot", "morning"],
    ),
    Boba(
        name="柠檬气泡乌龙",
        base="高山乌龙",
        sugar="微糖",
        ice="满冰",
        toppings=["柠檬片", "芦荟"],
        calories=150,
        slogan="清爽一击，让大脑重启到最佳状态 ⚡",
        tags=["mood_high", "hot", "morning"],
    ),
    Boba(
        name="玫瑰荔枝茶",
        base="正山小种红茶",
        sugar="半糖",
        ice="正常冰",
        toppings=["荔枝冻", "玫瑰花瓣"],
        calories=200,
        slogan="花香与果香交织，你本来就值得被宠 🌹",
        tags=["mood_high", "anytime"],
    ),
    Boba(
        name="焦糖燕麦拿铁",
        base="意式浓缩 + 燕麦奶",
        sugar="半糖焦糖",
        ice="少冰",
        toppings=["焦糖脆粒", "海盐奶泡"],
        calories=310,
        slogan="咸甜交错，用焦糖香气把下午撑过去 ☕",
        tags=["mood_low", "cold", "morning"],
    ),
    Boba(
        name="冬瓜桂圆茶",
        base="冬瓜茶 + 桂圆干",
        sugar="无糖",
        ice="去冰热饮",
        toppings=["枸杞", "红枣片"],
        calories=120,
        slogan="低因养生款，夜晚的温柔不需要咖啡因 🌙",
        tags=["evening", "cold", "mood_low"],
    ),
    Boba(
        name="百香果绿茶冰沙",
        base="茉莉绿茶",
        sugar="七分糖",
        ice="冰沙",
        toppings=["百香果粒", "椰果"],
        calories=230,
        slogan="热浪来袭？直接用冰沙反击 🌊",
        tags=["hot", "mood_high", "morning"],
    ),
    Boba(
        name="麻糬红豆抹茶",
        base="抹茶粉 + 豆浆",
        sugar="微糖",
        ice="去冰",
        toppings=["麻糬", "红豆", "抹茶粉"],
        calories=350,
        slogan="和风软糯，给自己一个小小的日系下午 🍡",
        tags=["mood_low", "evening", "cold"],
    ),
    Boba(
        name="椰椰芒芒冻饮",
        base="椰汁 + 芒果果泥",
        sugar="全糖",
        ice="超多冰",
        toppings=["芒果冻", "椰果", "西米"],
        calories=400,
        slogan="热带双重奏，让你瞬间进入度假模式 🥭",
        tags=["hot", "mood_high", "morning"],
    ),
    Boba(
        name="伯爵奶茶",
        base="伯爵红茶",
        sugar="三分糖",
        ice="少冰",
        toppings=["奶盖", "珍珠"],
        calories=260,
        slogan="佛手柑香气的英式优雅，今天你最精致 🫖",
        tags=["anytime", "mood_high", "cold"],
    ),
]

FUN_FACTS = [
    "珍珠奶茶的「珍珠」学名叫粉圆（Tapioca），是用木薯淀粉手工搓制的，每颗都要煮 30 分钟以上才够Q弹。",
    "台湾春水堂被公认为「珍珠奶茶发源地」，这杯饮料诞生于 1986 年——一位员工突发奇想把粉圆倒进奶茶里。",
    "一杯全糖珍珠奶茶大约含有 50-70g 糖，相当于 12-17 颗方糖，超过 WHO 每日建议摄入量的两倍。",
    "泰式奶茶的橙色来自「红茶粉 + 炼乳」的组合，部分店家还会加入八角和豆蔻，让香气更复杂。",
    "木薯是珍珠的原料，却也是世界第三大碳水来源（仅次于水稻和小麦），养活了超过 10 亿人口。",
    "奶茶在 17 世纪的英国就已出现——当时人们认为先加奶可以防止瓷杯因热茶而开裂。",
    "抹茶的咖啡因含量其实和咖啡相近，但其中的 L-茶氨酸会让人感到平静专注，不会像咖啡一样让人焦虑。",
    "珍珠奶茶在 2019-2020 年全球大爆发，带动木薯出口量剧增，直接提升了东南亚农民的收入。",
    "黑糖并不是用黑色的糖做的——它是甘蔗汁直接熬煮浓缩，保留了铁、钙等矿物质，比白糖更有营养。",
    "全球最贵的奶茶产自迪拜，售价约 2000 美元，使用了伯爵茶金箔和可食用宝石作为装饰。",
]

# ─────────────────────────────────────────────
#  MATCHING ENGINE
# ─────────────────────────────────────────────

def score_boba(boba: Boba, mood: int, hour: int, is_hot: bool) -> float:
    score = 0.0

    # Mood rules
    if mood <= 2:
        if "mood_low" in boba.tags:
            score += 40
        if "mood_high" in boba.tags:
            score -= 10
    elif mood >= 4:
        if "mood_high" in boba.tags:
            score += 35
        if "mood_low" in boba.tags:
            score -= 5
    else:  # mood == 3
        if "anytime" in boba.tags:
            score += 20
        else:
            score += 10

    # Weather rules
    if is_hot:
        if "hot" in boba.tags:
            score += 30
        if "cold" in boba.tags:
            score -= 15
    else:
        if "cold" in boba.tags:
            score += 25
        if "hot" in boba.tags:
            score -= 10

    # Time-of-day rules
    if hour >= 18 or hour < 6:   # evening / night
        if "evening" in boba.tags:
            score += 25
        if "morning" in boba.tags:
            score -= 20
    elif 6 <= hour < 11:         # morning
        if "morning" in boba.tags:
            score += 20
        if "evening" in boba.tags:
            score -= 10
    else:                         # afternoon
        if "anytime" in boba.tags:
            score += 10

    # Anytime bonus
    if "anytime" in boba.tags:
        score += 5

    # Small jitter so ties break differently each run
    score += random.uniform(0, 3)

    return max(score, 0.0)


def pick_top3(mood: int, hour: int, is_hot: bool) -> List[tuple]:
    scored = [(b, score_boba(b, mood, hour, is_hot)) for b in BOBA_DB]
    scored.sort(key=lambda x: x[1], reverse=True)
    top = scored[:3]
    # Normalise to 0-100 for the progress bar
    max_s = max(s for _, s in top) or 1
    return [(b, round(s / max_s * 100)) for b, s in top]


# ─────────────────────────────────────────────
#  REWARD INDEX
# ─────────────────────────────────────────────

def reward_index(mood: int, hour: int, is_hot: bool) -> tuple:
    base = mood * 10                       # 10-50
    if is_hot:
        base += 15                         # hot day = more deserving
    if 12 <= hour <= 14 or hour >= 20:
        base += 10                         # lunch break or late night bonus
    base = min(base, 100)

    if base >= 80:
        return base, "今天的你，宇宙级别值得犒劳！", "🌟🧋✨"
    elif base >= 60:
        return base, "表现不错，一杯奶茶刚刚好~", "💖🧋"
    elif base >= 40:
        return base, "平平无奇的一天，但你依然值得一杯好茶！", "🍵😊"
    else:
        return base, "别灰心，奶茶是最温柔的治愈系！", "🫂🧋"


# ─────────────────────────────────────────────
#  RENDER
# ─────────────────────────────────────────────

SUITABILITY_COLORS = ["red", "orange3", "yellow", "green3", "bright_green"]

def suit_bar(pct: int) -> Text:
    filled = round(pct / 10)
    bar_char_on  = "█"
    bar_char_off = "░"
    color = SUITABILITY_COLORS[min(filled // 2, 4)]
    t = Text()
    t.append(bar_char_on * filled, style=f"bold {color}")
    t.append(bar_char_off * (10 - filled), style="dim")
    t.append(f" {pct}%", style=f"bold {color}")
    return t


def render_table(recommendations: List[tuple], console: Console):
    table = Table(
        title="🧋 [bold magenta]为你推荐的三杯奶茶[/bold magenta] 🧋",
        box=box.ROUNDED,
        border_style="bright_magenta",
        header_style="bold pink1",
        show_lines=True,
        expand=True,
    )

    table.add_column("🥤 奶茶名", style="bold cyan", no_wrap=True)
    table.add_column("🍃 基底茶", style="green")
    table.add_column("🍬 糖度", justify="center")
    table.add_column("🧊 冰量", justify="center")
    table.add_column("⭐ 加料", style="yellow")
    table.add_column("🔥 热量(kcal)", justify="right", style="orange3")
    table.add_column("💯 适合程度", no_wrap=True)
    table.add_column("💬 Slogan", style="italic bright_white")

    rank_emoji = ["🥇", "🥈", "🥉"]

    for i, (boba, pct) in enumerate(recommendations):
        toppings_str = " · ".join(boba.toppings)
        table.add_row(
            f"{rank_emoji[i]} {boba.name}",
            boba.base,
            boba.sugar,
            boba.ice,
            toppings_str,
            str(boba.calories),
            suit_bar(pct),
            boba.slogan,
        )

    console.print()
    console.print(table)


def render_reward(score: int, msg: str, emoji: str, console: Console):
    # Colour gradient based on score
    if score >= 80:
        color = "bright_magenta"
    elif score >= 60:
        color = "hot_pink"
    elif score >= 40:
        color = "orchid"
    else:
        color = "plum4"

    bar_filled = round(score / 10)
    bar = "♥ " * bar_filled + "♡ " * (10 - bar_filled)

    content = Text(justify="center")
    content.append(f"{emoji}\n\n", style="bold")
    content.append(f"{bar}\n\n", style=color)
    content.append(f"今天值得犒劳自己指数：", style="bold white")
    content.append(f"{score} / 100\n\n", style=f"bold {color}")
    content.append(msg, style=f"italic {color}")

    panel = Panel(
        Align.center(content),
        title="[bold pink1]✨ 今日奖励指数 ✨[/bold pink1]",
        border_style=color,
        padding=(1, 4),
    )
    console.print()
    console.print(panel)


def render_fact(console: Console):
    fact = random.choice(FUN_FACTS)
    panel = Panel(
        f"[dim italic]{fact}[/dim italic]",
        title="[bold yellow]🎲 奶茶冷知识[/bold yellow]",
        border_style="yellow",
        padding=(0, 2),
    )
    console.print()
    console.print(panel)


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    console = Console()

    # ── Banner ──────────────────────────────
    console.print()
    console.print(Rule(style="bright_magenta"))
    banner = Text(justify="center")
    banner.append("🧋  Boba Mood Matcher  🧋\n", style="bold bright_magenta")
    banner.append("今天的你，适合喝哪杯奶茶？", style="italic pink1")
    console.print(Align.center(banner))
    console.print(Rule(style="bright_magenta"))
    console.print()

    # ── Q1: Mood ────────────────────────────
    console.print("[bold pink1]Q1.[/bold pink1] [white]今天心情如何？[/white]")
    console.print("  [dim]1 = 😞 很差  2 = 😕 不太好  3 = 😐 还行  4 = 😊 不错  5 = 🥳 超棒[/dim]")
    while True:
        raw = Prompt.ask("  [cyan]请输入 1-5[/cyan]")
        if raw.strip() in {"1", "2", "3", "4", "5"}:
            mood = int(raw.strip())
            break
        console.print("  [red]请输入 1 到 5 之间的数字哦～[/red]")

    # ── Q2: Time (auto) ─────────────────────
    now = datetime.datetime.now()
    hour = now.hour
    time_str = now.strftime("%H:%M")
    console.print(f"\n[bold pink1]Q2.[/bold pink1] [white]现在时间 → 自动检测为[/white] [bold cyan]{time_str}[/bold cyan] ✅")

    # ── Q3: Weather ─────────────────────────
    console.print()
    is_hot = Confirm.ask("[bold pink1]Q3.[/bold pink1] [white]天气热不热？（感觉需要冰饮）[/white]", default=True)

    # ── Processing ──────────────────────────
    console.print()
    console.print("[dim magenta]正在为你匹配最适合的奶茶...[/dim magenta] 🫧")

    recommendations = pick_top3(mood, hour, is_hot)

    # ── Table ───────────────────────────────
    render_table(recommendations, console)

    # ── Reward index ────────────────────────
    score, msg, emoji = reward_index(mood, hour, is_hot)
    render_reward(score, msg, emoji, console)

    # ── Fun fact ────────────────────────────
    render_fact(console)

    # ── Goodbye ─────────────────────────────
    console.print()
    console.print(Rule(style="bright_magenta"))
    console.print(Align.center(Text("喝完记得还我杯子 🧋  再见～", style="italic pink1")))
    console.print(Rule(style="bright_magenta"))
    console.print()


if __name__ == "__main__":
    main()
