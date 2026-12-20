# Mass Media English · 口语期末全材料

《传媒英语》口语期末的完整备考包 + 作业成品。**单文件网页双击即用，完全离线，不需要联网、不需要装任何东西。**

---

## 一、先看这个：3 小时背诵冲刺网页

### 🔗 在线直接用（推荐，手机也能开）

**https://dingziyun555.github.io/mass-media-english-oral-test/**

打开就能用，不用下载、不用装东西、断网也能用。收藏一下，碎片时间随时打开背。

### 本地文件

`deliverables/口语期末 · 3 小时背诵冲刺.html`（单文件，双击打开）

**这是整个包里最该用的东西。** 双击用浏览器打开即可（推荐 Chrome / Edge / Safari）。

### 里面有什么

| 模块 | 说明 |
|---|---|
| **3 小时计划** | 七轮排好的训练表，每轮都有「做什么 / 达标线 / 卡住了怎么办」。点「开始本轮」大计时器自动跳到对应模块 |
| **20 句骨架** | 六个话题共用的 20 个位置。**11 句一字不差**（死记），9 个位置只背句头和空 |
| **六个话题** | 六篇完整对话，每篇：起头句 + 4 个关键词 + 收尾句 + 时间体检 + 20 句正文 + 备用句 + 达标线 |
| **整句音标** | 每句下面一行英式 IPA，右侧小喇叭点一下朗读整句。工具条可一键开关 |
| **抽题自测** | 随机抽题 + 3 分钟倒计时 + 揭示 + 进度环，用来脱稿实战 |
| **发音表** | 71 个重点词，音标 + 中文 + 朗读 + 跟读计数 + 卡壳标红 |
| **考前速查卡** | 打印版（Ctrl+P 只输出这一页） |

### 颜色说明（六个话题区）

- 🟧 **深橙底 + 橙色左条** = 六个话题**一字不差**的死句（11 句）
- 🟨 浅橙底 = 句头相同、内容各篇不同（4 句）
- ⬜ 白底 = 本题独有内容（5 句）

顶部的「全部 20 句 / 只看 11 句共用 / 只看 9 句本篇」按钮可以筛选。

### 建议用法

1. 先按第 1 轮把 6 个起头句读顺（每句 3 遍，只求嘴顺不求快）
2. 第 2 轮只背 20 个骨架位置，11 句死记背到一字不差
3. 第 3、5 轮专攻发音：只练发音表里标红的卡壳词
4. 第 4 轮六题各限时 7 分钟
5. 第 6 轮脱稿实战：抽题 + 3 分钟 + 手机录音
6. 第 7 轮只看速查卡收尾

### 两个实用技巧

- **关掉音标背，打开音标跟读。** 卡住的句子再打开音标对着念三遍，比一直盯着看有效得多。
- **每题只背 5 句就够保底**：起头句 + 三个点 + 例子 + 收尾 ≈ 260 词 ≈ 2.2 分钟；再补 2 句备用句就到 3 分钟。网页里「时间体检」那一栏直接标了这句话在哪句。

---

## 二、文件清单

### `deliverables/` — 成品

> 仓库根目录另有 `docs/index.html`，是上面那个网页的副本，用于 GitHub Pages 在线发布。

**口语期末**
- `口语期末 · 3 小时背诵冲刺.html` — 上面那个网页（核心）
- `Oral Test 2026 - Six Topics in One Script (整合稿 v2).docx / .pdf` — **最终版整合稿**，六题共用 20 句骨架，21 页带页码
- `Oral Test 2026 - Pair Dialogue Scripts (Mass Media English).docx / .pdf` — 双人对话稿
- `Oral Test 2026 - One Continuous Script (通稿版).docx / .pdf` — 通稿版
- `口语单题稿 1–6.docx / .pdf` — 六个话题各自单题稿

**作业**
- `Assignment 1 - How the Writer Found Her Agents.docx / .pdf` — 任务一论文
- `Assignment 1 - Individual Oral Scripts 两人各一份.docx / .pdf`
- `Assignment 1 - Recording Script 文案（两版）.docx / .pdf`
- `Assignment 2 - Question 3 - Individual Oral Scripts 两人各一份.docx / .pdf`
- `Assignment 2 - Question 3 - Written Answer（书面写作版·一人一份）.docx / .pdf`
- `*.mp3` — 录音文件
- `*.txt` — 纯文本稿（方便手机上看 / 复制粘贴）

### `source/` — 源脚本

所有生成上面成品的脚本与数据，改完可以自己重建。

```
source/
├── data_int.py       # 整合稿主数据：六篇对话 + 20 句骨架（第三元素 True = 一字不差）
├── backup_lines.py   # 每题的 2 句备用句 + 扩展词表
├── data_flow.py      # 救场句库
├── weak_forms.py     # 功能词弱读音标表（77 条）
├── sprint_head.html  # 网页骨架 + 全部 CSS
├── sprint_tail.html  # 网页 JS：计时器 / 渲染 / 自测 / 发音表 / 速查卡
├── mkipa.py          # 音标合成器：人工音标优先 + espeak 补全 + 英式后处理
├── build_sprint.py   # 组装网页 → 交付 HTML
├── espw.c / espw2.c  # espeak-ng 的 C 封装（Python 绑定会段错误，见下）
├── ocr.swift         # 教材离线 OCR（自建 Swift + Vision 流程，不联网）
└── ocr/ocr_all.txt   # 教材全书 250 页 OCR 文本
```

---

## 三、怎么重建

### 网页（最常用）

```bash
cd source
python3 build_sprint.py
# 输出到上级目录的「口语期末 · 3 小时背诵冲刺.html」
```

### 音标（需要 espeak-ng）

Python 的 `phonemizer` / `espeakng_loader` 调用 `espeak_TextToPhonemes` 会**段错误**，所以仓库里自带了 C 封装：

```bash
pip install espeakng-loader
L=$(python3 -c "import espeakng_loader,os;print(os.path.dirname(espeakng_loader.get_library_path()))")
clang -O1 -o espw  espw.c  -Wl,-rpath,$L $L/libespeak-ng.dylib
clang -O1 -o espw2 espw2.c -Wl,-rpath,$L $L/libespeak-ng.dylib

python3 mkipa.py     # 重新生成 ipa_data.json
python3 build_sprint.py
```

音标用的语音是 `en-GB-x-rp`（英式 RP），和页面上原有的人工音标同一体系。

### 打印稿（docx → PDF）

```bash
python3 build_int2.py       # 生成 docx
python3 build_int2_html.py  # 生成 html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer \
  --print-to-pdf="int2.pdf" "int2.html"
```

---

## 四、几个技术说明

- **教材原文**用自建的 Swift + Vision 离线 OCR 抽取（`ocr.swift`），全程不联网。`dump.py` 可按页导出，**PDF 页码 = 教材页码 + 12**。
- **音标**是英式 RP。espeak 原始输出不能直接用，做了三层修正：
  1. 页面上原有的 71 个人工校订音标**优先**，不被机器结果覆盖
  2. 英式后处理：`ɐ→ə`、`ɛ→e`、`ɹ→r`，重音符号从「重读元音前」移到「音节起点」
  3. 功能词弱读表（`weak_forms.py`）：`a→ə`、`the→ðə`、`of→əv`、`have→həv` 等
- **网页是单文件自包含**：CSS、JS、音标数据全部内联，**零外部请求**，断网也能用。
- **计时器状态存在 localStorage**，刷新页面不丢进度。

---

## 五、一句话总结

> 六个话题不是六篇稿子，是 **11 句死句 + 9 个填空位**。背熟 11 句死句，其余 9 个位置现场填内容 —— 3 小时就够。
