# 来源、授权和使用范围

本库按词头和释义的语言收录汉英、英汉、汉汉和英英资料。包括普通话、粤语、古汉语及英语的字词典、同义词典、词义网络和双语术语表。只含词频、只有拼写、仅供分词或输入法使用的词表不在本次范围内。

每份压缩包内的 `NOTICE.txt` 写明了署名、版本和改动。`SOURCE.json` 记录来源和校验值。对外再发布时请带上适用的许可、署名与说明。各来源独立授权。[MIT 许可](tools/LICENSE) 仅适用于本仓库编写的 Python 工具。上游按固定地址更新的文件可能已与快照不同。

## 维基词典

原文由 [英文维基词典](https://en.wiktionary.org/wiki/Wiktionary:Copyrights) 与 [中文维基词典](https://zh.wiktionary.org/) 贡献者编写。[Kaikki 英文版](https://kaikki.org/dictionary/rawdata.html) 和 [中文版](https://kaikki.org/zhwiktionary/rawdata.html) 使用 [Wiktextract](https://github.com/tatuylonen/wiktextract) 提取机器可读数据。本次使用英文站 2026-10-01 和中文站 2026-12-01 的转储。两站发布日期不同。

依据 [Wikimedia 使用条款第 7 节](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use#7._Licensing_of_Content) 采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。每条的 `source` 指向对应词条，页面历史列出贡献者。引用时应保留链接、作者归属、许可和改动说明。引用提取工具可参考 [Tatu Ylonen, LREC 2022](https://aclanthology.org/2022.lrec-1.140/)。

- 释义文件保留 `word`、词性 `pos` 和 `senses`。每个义项含一组 `glosses` 和可选标签。过滤没有释义的义项和纯重定向，略去发音、例句和音频。词头语言采用条目的 `lang_code`，释义语言按站点区分，所以仍可能出现外来语、字母和标点。
- 翻译表取自两个站点母语词头下的 `translations`，只留对方语言的译词。可选字段包括义项提示、罗马字和标签。英语条目下的汉语翻译按 zh 或 cmn 筛选。释义表和翻译表互有重叠。
- 同一词头可以对应多个词性、词源或义项。记录数不能直接当作独立词头数。中文释义沿用上游繁简体，搜索时可分别尝试两种字形。

## 转载限制及另行获取的资源

| 资源 | 处理方式 |
| --- | --- |
| [教育部四部辞典](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html) | 收录文字原包与各自的完整 ODT 使用说明，单列在禁止改作分区。按 CC BY-ND 3.0 TW 及附加声明保留署名与版本，不得修改词条或改作简体。 |
| [Project Gutenberg](https://www.gutenberg.org/policy/license.html) | 历史词典随书附完整声明。本库免费提供，作品的美国公版状态不自动适用于其他地区。 |
| [Cambridge Dictionary](https://dictionary.cambridge.org/us/license.html) · [开发者入口](https://dictionary.cambridge.org/develop.html) | 剑桥提供数据许可洽询和 API。未获得公开再分发许可，未上传正文。 |
| [ECDICT 项目](https://github.com/skywind3000/ECDICT) · [发布文件](https://github.com/skywind3000/ECDICT/releases) | 项目列有 MIT 许可，简介同时说明外部词表、抓取资料等多项来源。未逐项确认这些原始内容的转载权，仅保留入口。 |
| [chinese-xinhua](https://github.com/pwxcoo/chinese-xinhua#copyright) | 作者说明数据抓取自多个网站。未找到原文统一的开放授权。 |
| [粵典 words.hk](https://words.hk/faiman/request_data/) · [使用条款](https://words.hk/base/hoifong/) | 开放部分按非商业条款提供，须经上游索取数据。 |
| [中文詞彙網路 CWN](https://github.com/lopentu/CwnWeb/blob/master/index.html) | 项目页面注明仅供学术使用，转载须同意。另有明确授权的 Chinese Open Wordnet（COW）已独立收录。 |
| [萌典](https://www.moedict.tw/about.html) | 可另查整理版与 API。为避免把同一来源重复计入词典数量，此处保留相应的官方原包。 |

## 从原始文件生成派生数据

使用 Python 3.10 及以上版本，仅依赖标准库。上游原始地址与 SHA-256 可在每个包的 SOURCE.json 中找到。维基词典原始压缩文件含许多语言，下载后可以流式处理，无需解压整个转储。

```sh
python3 tools/wiktionary.py zh zhwiktionary.jsonl.gz --out output
python3 tools/wiktionary.py en enwiktionary.jsonl.gz --out output
python3 tools/convert.py unihan Unihan.zip unihan.tsv
python3 tools/convert.py cow WordNet-3.0.tar.gz wn-data-cmn.tab cow.jsonl
```

维基词典命令中的 zh 和 en 表示来源站点。每个站点各生成两份释义和一份翻译表。文件名按词头语言在前、目标语言在后排列。Unihan 仅提取 kDefinition。COW 按同义词集编号连接 WordNet 3.0 英文释义，保留原始编号，不能直接换用其他版本的编号。
