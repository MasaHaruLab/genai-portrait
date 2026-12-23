# 人像照片对照工具 · GenAI Portrait

想看换背景后脸上的光还自然吗？把修改前后的照片并排放在一张图上，看发丝边缘、肤色和阴影能不能对上。这个版本基于 [grapeot/genai_portrait_skill](https://github.com/grapeot/genai_portrait_skill)，扩展了模型接口选项。保留上游 MIT 许可证与合成人像示例。给 AI 读的用法在 `skills/skill_genai_portrait.md`。

**先做一张对照图**。下载 master 分支 ZIP 并解压，在含 pyproject.toml 的目录运行。需要 uv 和 Python 3.12。首次安装要联网，之后的测试和拼图都在本地完成，不用密钥。

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python '.[dev]'
.venv/bin/python -m pytest -q
.venv/bin/genai-portrait inspect examples/assets/synthetic_white_input.png examples/assets/synthetic_dark_final.png --output review.jpg
.venv/bin/python -c 'from PIL import Image; im=Image.open("review.jpg"); print(im.size); im.verify()'
```

应看到 11 个测试通过，目录里多出一张 1352 × 736 的 review.jpg。要比较自己的两张照片，只替换 inspect 后的两个输入路径。示例的两张照片已经在仓里。

另一个命令 edit 会调用所选模型，可能上传图片并产生费用。这里没有执行在线编辑，也没有验证各家模型的出图能力。

## English

Compare lighting, skin tones and edges side by side. Download the master branch ZIP, extract it and run the block above next to pyproject.toml with uv and Python 3.12. Installation needs a connection. The 11 tests and the comparison use no API credentials. Expect a 1352 × 736 review.jpg from two bundled synthetic photos. Replace the two input paths to compare local files. The separate edit command may send images to a provider and incur charges. Online editing has not been tested here. The agent skill is in `skills/skill_genai_portrait.md`. Adapted from grapeot/genai_portrait_skill under MIT.
