import os, re, shutil

SRC = "/home/aaron/.hermes/skills/twelve-dim-positioning/templates/dimensions.md"
DESK = "/mnt/c/Users/Aaron/Desktop"
OUTDIR = os.path.join(DESK, "十二维定位Skill-提示词")

s = open(SRC, encoding="utf-8").read()
lines = s.split("\n")

heads = [(i, l) for i, l in enumerate(lines) if l.startswith("## ")]
sections = []
for idx, (ln, title) in enumerate(heads):
    end = heads[idx + 1][0] if idx + 1 < len(heads) else len(lines)
    sections.append((title, ln, end))

# 按出现顺序给固定文件名（顺序即 12 维）
FILES = [
    "00-通用开场.md",
    "00b-素材自检（⑨⑩⑪⑫必读）.md",
    "01-经历底色.md",
    "02-价值观与红线.md",
    "03-表达基因.md",
    "04-做号恐惧.md",
    "05-能力与方向.md",
    "06-遗憾.md",
    "07-人生意义.md",
    "08-重生仪式（收尾维）.md",
    "09-底色.md",
    "10-本色.md",
    "11-专业色.md",
    "12-变现路径.md",
    "13-5维速通版.md",
]

if os.path.exists(OUTDIR):
    shutil.rmtree(OUTDIR)
os.makedirs(OUTDIR)

# 抬头（到第一个 ## 之前）
header = "\n".join(lines[:sections[0][1]]).strip()

written = []
for (title, ln, end), fname in zip(sections, FILES):
    body = "\n".join(lines[ln:end]).strip()
    clean = title.replace("## ", "").strip()
    content = (
        f"# {clean}\n\n"
        f"> 从「十二维定位 Skill」拆出 · **逐维复制，一次一维**\n"
        f"> 文件：桌面 / 十二维定位Skill-提示词 / {fname}\n\n"
        f"{body}\n"
    )
    open(os.path.join(OUTDIR, fname), "w", encoding="utf-8").write(content)
    written.append((fname, clean, len(content)))

print("=== 单维文件 ===")
for f, c, n in written:
    print(f"  {f:38s} {n:6d} chars  | {c}")
print("\n总计:", len(written), "个文件")

# ---- 合订本 ----
book = [
    "# 十二维定位 Skill · 完整提示词（12 维）",
    "",
    "> 方法来源：姜胡说知识库 + 飞书《新人村五期 Day1》八维采访 SOP",
    "> 版本：v1.0 · 2026-11-30 · 达尔文评估 89.5/100",
    "",
    "---",
    "",
    "## 怎么用",
    "",
    "**逐维复制，一次一维。** 不要把整份粘给 AI —— 文件里含 12 套角色设定、阶段四合成指令、",
    "以及两个起点指令（通用开场说「先做第 ① 维」，文末速通版说「只做 ⑤→⑨→⑩→⑪→⑫」），",
    "整份粘进去 AI 会自由发挥。",
    "",
    "```",
    "第 1 步  复制「00-通用开场」→ 发给 AI",
    "第 2 步  复制你要做的那一维 → 接着发给 AI",
    "第 3 步  AI 问 · 你答（不替你总结）",
    "第 4 步  每维结束：出报告 + 评分 + 存档 + 问「都存好了吗？」",
    "第 5 步  确认后再进下一维",
    "```",
    "",
    "**存档目录**：`~/workspace/ip-book/{维度名}-第{N}次.md`",
    "",
    "---",
    "",
    "## 12 维速查",
    "",
    "| # | 维度 | 次数 | 产出 | 门槛 | 约耗时 |",
    "|---|---|---|---|---|---|",
    "| ① | 经历底色 | ≥2 | 10 个话题故事素材 + 精力状态 | 80 | 40-90 分/次 |",
    "| ② | 价值观与红线 | 1 | ≥3 条价值观 + ≥2 条红线 | 70 | 15-20 分 |",
    "| ③ | 表达基因 | 1 | 说话方式/风格/审美红线 | 70 | 10-15 分 |",
    "| ④ | 做号恐惧 | 1 | 恐惧素材 + 被看见的恐惧 | 不评 | 10-15 分 |",
    "| ⑤ | 能力与方向 | 1 | 核心能力 + 已付费验证的能力 | 70 | 15-20 分 |",
    "| ⑥ | 遗憾 | 1 | 遗憾报告（能补/只能放下） | 70 | 15-20 分 |",
    "| ⑦ | 人生意义 | 1 | 使命一句话（本人说） | 70 | 20-30 分 |",
    "| ⑧ | 重生仪式 | 可选 | 判决书+宣言+信+3承诺（**收尾维，⑫ 之后做**） | 不评 | 15-20 分 |",
    "| ⑨ | 底色 | 1 | 三观 + 立场清单（支持3/反对3） | 70 | 15-20 分 |",
    "| ⑩ | 本色 | 1 | 3 个核心故事 + 个性 + 独特价值 | 70 | 15-20 分 |",
    "| ⑪ | 专业色 | 1 | 主入口 + 能力模块 + 目标人群 | 70 | 15-20 分 |",
    "| ⑫ | 变现路径 | 1 | 商业模式 + 产品阶梯 + 闭环自检 | 80 | 20-30 分 |",
    "",
    "> 全量 4-8 小时 ｜ 分阶段 每次 30-60 分钟 ｜ 速通 60-90 分钟",
    "> **40 分钟做不出合规定位书** —— 宁可诚实说做不到，也不承诺假的。",
    "",
    "---",
    "",
    "## ⚠️ 4 条铁律",
    "",
    "1. **AI 问，你答。AI 不替你总结、不替你回答。**",
    "2. **每题最多追 2-3 层**，追到情绪和具体例子",
    "3. **答不上就跳过**，连 3 个不知道标「待补采」",
    "4. **每维采完出报告 + 评分 + 存档 + 问「都存好了吗？」**",
    "",
    "---",
    "",
    "## 📂 单维文件导航",
    "",
    "| 文件 | 维度 | 说明 |",
    "|---|---|---|",
]
for f, c, _ in written:
    desc = ""
    if "00-" == f[:3] and "b-" not in f:
        desc = "每次对话第一句发这个"
    elif "00b-" in f:
        desc = "⑨⑩⑪⑫ 每维开头必须加"
    elif f.startswith("08"):
        desc = "**收尾维**，放在 ⑫ 之后做"
    elif f.startswith("13"):
        desc = "时间不够时用"
    else:
        desc = "采 1 次"
    book.append(f"| `{f}` | {c.split('·')[0].strip()} | {desc} |")

book += ["", "---", "", "---", ""]
book.append(header)

for (title, ln, end), fname in zip(sections, FILES):
    body = "\n".join(lines[ln:end]).strip()
    clean = title.replace("## ", "").strip()
    book.append(f"\n<!-- ===== {fname} ===== -->\n")
    book.append(f"## {clean}\n")
    book.append(f"*（独立文件：`桌面 / 十二维定位Skill-提示词 / {fname}`）*\n")
    book.append(body)
    book.append("\n---\n")

book.append("\n*2026-11-30 · 周盛 / 视频号「周盛说」 · MIT · 引用胡子哥原话请标注「胡子哥原话」*\n")

BOOKPATH = os.path.join(DESK, "十二维定位Skill-完整提示词.md")
open(BOOKPATH, "w", encoding="utf-8").write("\n".join(book))
print("\n=== 合订本 ===")
print("路径:", BOOKPATH)
print("大小:", os.path.getsize(BOOKPATH), "chars /", len("\n".join(book).split(chr(10))), "lines")
