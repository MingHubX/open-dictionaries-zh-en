# 中英词典集

[**一次下载全部词典（ZIP · 326.0 MB）**](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/all-dictionaries.zip)　|　[分包下载](https://github.com/MingHubX/open-dictionaries-zh-en/releases/tag/v2026.12.27)　|　[来源与授权](SOURCES.md)　|　[SHA-256](SHA256SUMS)

按词头和释义语言整理的汉英、英汉、汉汉与英英词典。2026 年 12 月 27 日版共 **35 个数据包**。同一词典的不同方向各自成包，多个文件格式合放在同一包中。数据文件位于 Releases，仓库保留目录、校验值与工具。

**常用下载**　[汉英 CC-CEDICT](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/cedict.zip) · [英汉 FreeDict](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/freedict.zip) · [汉汉维基词典](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-zh-zh.zip) · [英英维基词典](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-en-en.zip)

- 想批量处理维基词典，可下载四个方向的 JSONL 释义文件。双语方向另有翻译表，每条记录均带原文链接。
- 查学科用语可打开 [英汉术语目录](TERMS.md)。141 个来源按文件内容去重后有 139 份 CSV，共 1,682,824 行，其中 1,682,814 行同时填写了中英文名称。
- 需要导入词典软件时，FreeDict 包含 StarDict、DICT 和 SLOB。《康熙字典》的 MDX 与 MDD 需要放在同一目录。

## 文件目录

点击词典名查看上游，点击大小直接下载 ZIP。每个包内有署名、使用条件和来源。字音、词头、义项及表格记录的统计口径不同，重叠部分未按词义去重。

### 汉英与英汉

| 词典与来源 | 格式 | 文件内容 | 许可或使用条件 | 下载 |
| --- | --- | ---: | --- | ---: |
| [CC-CEDICT](https://www.mdbg.net/chinese/dictionary?page=cc-cedict) | TXT · UTF-8 | 125,674 条 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 4.00 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/cedict.zip) |
| [FreeDict / WikDict 英汉词典](https://download.freedict.org/dictionaries/eng-zho/2026.12.07/) | TEI XML · StarDict · DICT · SLOB | 19,345 条 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 4.81 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/freedict.zip) |
| [维基词典 · 汉英释义](https://kaikki.org/dictionary/rawdata.html) | JSONL | 195,079 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 8.14 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-zh-en.zip) |
| [维基词典 · 英汉释义](https://kaikki.org/zhwiktionary/rawdata.html) | JSONL | 95,146 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 2.53 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-en-zh.zip) |
| [维基词典 · 汉英翻译表](https://kaikki.org/zhwiktionary/rawdata.html) | JSONL | 27,186 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 0.80 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-zh-en-translations.zip) |
| [维基词典 · 英汉翻译表](https://kaikki.org/dictionary/rawdata.html) | JSONL | 53,256 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 3.47 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-en-zh-translations.zip) |
| [國家教育研究院学科术语表](https://data.gov.tw/dataset/15398) | CSV | 139 份 CSV | [OGDL 1.0](https://data.gov.tw/license) | [↓ 31.04 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/naer.zip) |
| [Chinese Open Wordnet 汉英对照](https://github.com/omwn/omw-data/tree/main/wns/cow) | JSONL · TAB | 79,797 个词义映射 | [COW + WordNet 3.0](https://github.com/omwn/omw-data/blob/main/wns/cow/LICENSE) | [↓ 4.79 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/cow.zip) |
| [Unihan 汉字英释](https://www.unicode.org/reports/tr38/) | TSV | 23,285 条 | [Unicode-3.0](https://www.unicode.org/license.txt) | [↓ 0.44 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/unihan.zip) |
| [Make Me a Hanzi](https://github.com/skishore/makemeahanzi) | JSONL | 9,516 条有英释 | [LGPL-3.0+](https://www.gnu.org/licenses/lgpl-3.0.html) | [↓ 0.37 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/hanzi.zip) |
| [CC-Canto 粤英词典](https://www.cccanto.org/download.html) | TXT · UTF-8 | 34,335 条 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [↓ 3.17 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/canto.zip) |

### 汉汉

| 词典与来源 | 格式 | 文件内容 | 许可或使用条件 | 下载 |
| --- | --- | ---: | --- | ---: |
| [维基词典 · 汉汉释义](https://kaikki.org/zhwiktionary/rawdata.html) | JSONL | 82,192 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 3.62 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-zh-zh.zip) |
| [开放汉语字典](https://github.com/kfcd/hyzd) | TSV | 6,427 条字音 | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) | [↓ 0.14 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/hyzd.zip) |
| [开放粤语字典](https://github.com/kfcd/yyzd) | TSV | 6,577 条字音 | [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/) | [↓ 0.08 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/yyzd.zip) |
| [康熙字典 · WFG 版](https://fgwang.blogspot.com/2018/12/blog-post_10.html) | MDX + MDD | 1 组词库与资源 | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | [↓ 57.50 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/kangxi.zip) |
| [說文解字注](https://github.com/cjkvi/cjkvi-dict) | XML | 11,246 个字头标签 | [GPL-2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) | [↓ 1.89 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/shuowen.zip) |
| [校正宋本廣韻](https://github.com/cjkvi/cjkvi-dict) | XML | 25,551 个字头标签 | [GPL-2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) | [↓ 0.61 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/guangyun.zip) |
| [學生字典](https://github.com/cjkvi/cjkvi-dict) | TXT | 8,683 行字头及附字 | [GPL-2.0](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html) | [↓ 0.53 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/xuesheng.zip) |

### 英英

| 词典与来源 | 格式 | 文件内容 | 许可或使用条件 | 下载 |
| --- | --- | ---: | --- | ---: |
| [维基词典 · 英英释义](https://kaikki.org/dictionary/rawdata.html) | JSONL | 1,497,828 条记录 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 50.98 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wiki-en-en.zip) |
| [Open English Wordnet 2026+](https://en-word.net/downloads) | XML · JSON · WNDB | 120,579 个同义词集 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [↓ 34.51 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/oewn.zip) |
| [WordNet 3.0](https://wordnet.princeton.edu/) | WNDB · tar.gz | 117,659 个同义词集 | [WordNet 3.0](https://wordnet.princeton.edu/license-and-commercial-use) | [↓ 11.54 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wordnet.zip) |
| [Wordset Dictionary](https://github.com/wordset/wordset-dictionary) | JSON | 108,128 条有释义 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | [↓ 17.43 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/wordset.zip) |
| [GNU GCIDE](https://gcide.gnu.org.ua/about) | CIDE · tar.xz | 131,563 个 ent 标签 | [GPL-3.0+](https://www.gnu.org/licenses/gpl-3.0.html) | [↓ 14.82 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/gcide.zip) |
| [FOLDOC 计算机词典](https://foldoc.org/) | TXT | 15,282 行词头及标题 | [GFDL-1.1+](https://www.gnu.org/licenses/old-licenses/fdl-1.1.html) | [↓ 2.18 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/foldoc.zip) |

### 汉汉 · 仅按原样转载

以下四部辞典单独列出。保留官方文字原包与完整使用说明，不得改写词条或转为简体。

| 词典与来源 | 格式 | 文件内容 | 许可或使用条件 | 下载 |
| --- | --- | ---: | --- | ---: |
| [重編國語辭典修訂本](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html) | XLSX 原包 | 163,909 数据行 | [CC BY-ND 3.0 TW](https://creativecommons.org/licenses/by-nd/3.0/tw/) | [↓ 30.66 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/moe-revised.zip) |
| [國語辭典簡編本](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html) | XLSX 原包 | 45,178 数据行 | [CC BY-ND 3.0 TW](https://creativecommons.org/licenses/by-nd/3.0/tw/) | [↓ 6.99 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/moe-concised.zip) |
| [國語小字典](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html) | XLSX 原包 | 4,719 数据行 | [CC BY-ND 3.0 TW](https://creativecommons.org/licenses/by-nd/3.0/tw/) | [↓ 1.21 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/moe-mini.zip) |
| [成語典](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html) | XLSX 原包 | 5,489 数据行 | [CC BY-ND 3.0 TW](https://creativecommons.org/licenses/by-nd/3.0/tw/) | [↓ 5.39 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/moe-idioms.zip) |

### 英英 · 美国公版及历史资料

本组由 Project Gutenberg 提供或收录。美国以外地区请核对当地作品状态。电子书原件含[完整使用条款](https://www.gutenberg.org/policy/license.html)。

| 词典与来源 | 格式 | 文件内容 | 许可或使用条件 | 下载 |
| --- | --- | ---: | --- | ---: |
| [Webster’s Unabridged Dictionary](https://www.gutenberg.org/ebooks/29765) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 10.66 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/webster.zip) |
| [Roget 英语分类同义词典](https://www.gutenberg.org/ebooks/10681) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 0.60 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/roget.zip) |
| [Soule 英语近义表达词典](https://www.gutenberg.org/ebooks/38390) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 0.80 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/soule.zip) |
| [Moby Thesaurus II](https://www.gutenberg.org/ebooks/3202) | TXT | 30,260 行同义词组 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 9.29 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/moby.zip) |
| [The Jargon File 4.2.2](https://www.gutenberg.org/ebooks/3008) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 0.64 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/jargon.zip) |
| [1811 英语俚语词典](https://www.gutenberg.org/ebooks/5402) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 0.21 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/grose.zip) |
| [魔鬼辞典 · 讽刺文学](https://www.gutenberg.org/ebooks/972) | TXT | 1 部全文 | [美国公版 · PG 条款](https://www.gutenberg.org/policy/license.html) | [↓ 0.17 MB](https://github.com/MingHubX/open-dictionaries-zh-en/releases/download/v2026.12.27/devil.zip) |

## 按需下载

下载脚本使用 Python 3.10 及以上版本，无需安装第三方包。默认保存到当前目录的 downloads 文件夹。下载完成后自动核对文件大小和 SHA-256，遇到同名但校验不符的文件会保留原文件并提示。

```sh
git clone https://github.com/MingHubX/open-dictionaries-zh-en.git
cd open-dictionaries-zh-en
python3 download.py                          # 列出编号、方向和大小
python3 download.py cedict freedict          # 两本常用双语词典
python3 download.py zh-en en-zh              # 双语两个方向
python3 download.py zh-zh en-en --open-only  # 跳过禁止改作及美国公版分区
python3 download.py all                      # 下载全部独立包
python3 download.py all --verify             # 离线校验已下载的所有独立包
```

[机器可读清单](catalog.json) 列出每个包的格式、版本、原始地址、许可、改动与校验值。若通过全量 ZIP 下载，解压一层后可在该目录运行 `shasum -a 256 -c SHA256SUMS`。

## 维基词典数据量

| 文件编号 | 记录 | 不同词头写法 | 义项或译词记录 |
| --- | ---: | ---: | ---: |
| `wiki-en-en` | 1,497,828 | 1,395,301 | 1,793,713 |
| `wiki-en-zh-translations` | 53,256 | 50,385 | 95,397 |
| `wiki-en-zh` | 95,146 | 87,116 | 125,391 |
| `wiki-zh-en-translations` | 27,186 | 27,071 | 42,690 |
| `wiki-zh-en` | 195,079 | 177,356 | 259,125 |
| `wiki-zh-zh` | 82,192 | 75,150 | 111,190 |

词头按原始字符串区分，保留大小写、繁简体和符号。释义文件和翻译表的来源不同，详见[字段与导出方法](SOURCES.md)。

## 收录边界

优先收录可核实来源且有公开转载条款的数据。这里是一次可复查的快照，无法证明已覆盖互联网上所有词典。独立发布的词典、同源派生版和术语汇编之间可能有重叠。

[剑桥词典](https://dictionary.cambridge.org/us/license.html) 提供授权洽询，未收录其正文。ECDICT、抓取版《新华字典》、粵典等保留[原项目与获取入口](SOURCES.md)。各包使用条件分别适用，脚本的 MIT 许可仅覆盖代码。
