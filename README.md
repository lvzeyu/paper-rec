# Paper-Rec

[English](README_en.md)

用于学术论文追踪的 Claude Code 技能集。自动从 CrossRef 抓取你关注的期刊和学者的最新论文，保存为 Obsidian 笔记，并生成带研究相关性分析的每日简报。

## 功能

| 技能 | 触发词 | 说明 |
|------|--------|------|
| **paper-grab** | `paper grab` / `抓论文` | 抓取最新论文，保存为 Obsidian 笔记 |
| **paper-brief** | `paper brief` / `论文简报` | 分析未读论文，生成每日简报 |
| **add-journal** | `add journal` / `添加期刊` | 添加要追踪的期刊 |
| **add-scholar** | `add scholar` / `添加学者` | 添加要追踪的学者（通过 ORCID） |

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 复制技能到 Claude Code

```bash
cp -r paper-rec ~/.claude/skills/paper-rec
```

### 3. 配置

```bash
cd ~/.claude/skills/paper-rec
cp config.example.yaml config.yaml
```

编辑 `config.yaml`，至少修改以下两项：

```yaml
# 你的 Obsidian 笔记库路径
vault_path: /path/to/your/obsidian/vault

# 你的研究兴趣（用于论文相关性排序）
research_interests: |
  我的研究发现是计算社会科学. 关注的方法主要在于大数据分析(包括文本, 移动数据等), 自然语言处理, 网络分析, 机器学习, 深度学习等计算方法在社会科学中的应用. 关注的话题有opinion/political polarization, opinion dynamics, social science methodology, AI for social science, LLMs in social science, mobility segregation等
```

### 4. 开始使用

在 Claude Code 中输入：

- `paper grab` — 抓取最新论文
- `paper brief` — 生成论文分析简报
- `add journal American Journal of Sociology` — 添加期刊
- `add scholar James Evans` — 添加学者

## 配置说明

| 字段 | 说明 | 默认值 |
|------|------|--------|
| `language` | 简报语言 `zh` / `en` | `en` |
| `vault_path` | Obsidian 笔记库绝对路径 | （必填） |
| `papers_dir` | 论文笔记目录 | `PaperRec/Papers` |
| `daily_dir` | 每日简报目录 | `PaperRec/Daily` |
| `fetch_rows` | 每个来源抓取的论文数 | `5` |
| `crossref_mailto` | CrossRef 礼貌池邮箱（加快 API） | `""` |
| `research_interests` | 研究兴趣描述 | （建议填写） |
| `journals` | 追踪的期刊列表 | `[]` |
| `scholars` | 追踪的学者列表 | `[]` |

## 产出结构

```
你的 Obsidian 笔记库/
└── PaperRec/
    ├── Papers/
    │   ├── American Sociological Review/
    │   │   └── 2026-Q1/
    │   │       └── Living with Ghosts.md
    │   └── James A. Evans/
    │       └── 2026-Q1/
    │           └── AI tools expand scientists impact.md
    └── Daily/
        └── 2026-03-16.md
```

## 环境要求

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI
- Python 3.8+
- Obsidian 笔记库（或任意 Markdown 文件夹）
