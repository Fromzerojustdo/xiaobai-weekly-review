# 小白周复盘 Skill · v0.1.0

输入：日复盘、上周结论、可选时间及项目资料。
输出：周报告、实验候选、待审核长期结论。

## 使用
1. 在支持 Agent Skills 的 Agent 中，将本仓库根目录作为 `xiaobai-weekly-review` Skill 安装到产品指定位置，或打开仓库并明确要求读取 `SKILL.md` 及其引用文件。GitHub 本身不执行 Skill。
2. 提供当次输入或授权数据源。
3. 调用示例：按我的周复盘 Skill 复盘最近七天。
4. 审阅结果，根据 `AGENTS.md` 迭代。

## 隐私
仓库只保存方法、空白模板、合成案例和变更记录。真实日记、账单、凭证、原始附件和报告不得提交；提交前检查差异。

## 验收
`python tests/validate_structure.py` 检查结构；`tests/acceptance.md` 为待执行的语义回归用例。未完成真实数据端到端验证。

## 来源
由 `xiaobai-personal-skills` v0.1.0 拆分，原提交 `47c3915d56c0f6a73bbc984f25aede4c6c496b31`。原 Skill 内容及参考模板保持不变；独立仓库重新建立 Git 历史。

格式参考：https://agentskills.io/specification
