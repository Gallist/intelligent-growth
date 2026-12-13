# 贡献指南

感谢参与改进。提交代码前请先创建 Issue 或 Discussion，说明目标、当前行为和验收方式。

## 提交内容

- 保留与改动相关的最小代码和文档。
- 新组件附带用途、输入、限制和可复现示例。
- 修复问题附上复现步骤、失败证据和修复后的验证结果。
- 第三方代码、字体、图片、音频或模型权重必须注明来源和许可证。

## 禁止提交

- 密钥、令牌、Cookie、账号凭据和个人联系信息。
- 本机绝对路径、私有 Notion 链接、内部日志和未脱敏的模型请求。
- 未经授权的人像、原声、标杆视频、截图或商业字体。
- 大型渲染产物。请通过 Issue 提供可复现命令或外部演示链接。

## 验证

TypeScript 工程至少运行：

```bash
npm ci
npm run typecheck
```

Python 脚本至少运行语法检查：

```bash
python3 -m compileall -q production
```

Shell 脚本至少运行：

```bash
zsh -n path/to/script.sh
```
