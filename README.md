# Paper Witness · 论文转学术汇报

从 SKILL.md 开始。复用 SlideLedger 模板引擎，增加逐主张的原句定位、单位核查和发布复核清单。Python 3.10+，python-pptx 1.0.2、Pillow、lxml；PDF 可用 PyMuPDF 或 Poppler，导出用 LibreOffice，DOCX 可用 python-docx。无需云服务。安装示例：`python -m pip install python-pptx==1.0.2 Pillow lxml pymupdf python-docx`，另装系统字体和 LibreOffice。

最小示例（仅合成数据）：`python example/make_example.py --out demo`，再 `python sliderun.py --input demo --paper demo/paper.md --template demo/template.pptx --work demo-work --out demo-output --max-slides 6`。示例输出：deck.pptx、result.json、witness.json 和可用时的渲染预览。自动初稿仅用于启动；编辑现有稿、指定图表或多来源时按 SKILL.md 人工编排。详细示例见 example/README.md。始终用独立的新工作目录。

运行 `python benchmark.py` 复算合成对照。偏移基于 NFKC 和空白折叠后的页文本，右端不含。词面命中不能证明组别、因果或图像正确；单位词表有限，表格、推算、OCR 和跨页引文须人工复核。维护反馈请在本仓库 Issues 附脱敏复现步骤和软件版本。
