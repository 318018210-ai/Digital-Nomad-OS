# Prompt Lab V1

Digital Nomad OS 的个人提示词工作台。当前版本是一个无依赖、纯前端原型。

## 当前功能
- 将任务目标、角色、背景、约束和交付格式组合成结构化提示词
- 复制生成结果，粘贴到 ChatGPT、Claude、Gemini 等模型执行
- 将常用提示词保存在当前浏览器的 localStorage
- 不需要 API Key，不向第三方服务发送表单内容

## 运行
直接用浏览器打开 `index.html` 即可。也可以从仓库根目录启动一个静态服务器：

```bash
python -m http.server 8000
```

然后访问 `http://localhost:8000/modules/prompt-lab/`。

## 当前边界
V1 做的是提示词结构化和模板生成，不是由 LLM 自动评估质量，也不代表输出已经验证。生成结果仍需交给目标模型执行并检查。

## 路线图
- [x] V1：结构化提示词生成、复制、本地保存
- [ ] V1.1：提示词分类、标签、搜索、导入/导出 JSON
- [ ] V2：用户可配置模型 API，加入“生成 -> 执行 -> 评估 -> 改写”闭环；API Key 只保存在本地或安全后端，不提交到 Git
- [ ] V2.1：接入 GEPA 做基于反馈的迭代优化（先评估依赖和运行成本）
- [ ] V3：研究 DSPy，将优化能力用于 Nomad OS Agent 工作流

## 开源项目参考
- Prompt Optimizer: https://github.com/linshenkx/prompt-optimizer
- GEPA: https://github.com/gepa-ai/gepa
- DSPy: https://github.com/stanfordnlp/dspy

集成前需分别核对上游许可证、依赖和部署方式。不要直接复制上游代码而忽略其许可证义务。
