# Digital Nomad OS · Modules

Digital Nomad OS 的独立功能模块目录。每个模块应有自己的入口、说明文档和版本/构建状态。

## AI Prompt Lab

- **定位**：个人提示词工作台
- **模块概览 / 构建进度**：[打开 status.html](./prompt-lab/status.html)
- **工作区**：[打开 Prompt Lab](./prompt-lab/index.html)
- **说明文档**：[README](./prompt-lab/README.md)
- **当前版本**：V1 原型
- **开发分支**：`feature/prompt-lab-v1`
- **当前状态**：代码已提交；待 Windows 本地运行与交互验收

### 模块约定

1. 模块应独立可打开，避免与 OS 核心运行时强耦合。
2. 模块概览负责说明定位、版本、构建状态和下一里程碑。
3. 实际工作区与状态页分离，方便独立开发和验收。
4. 接入模型 API 前必须明确数据流、密钥存储和费用边界。
