# ci-demo

GitHub Actions 练习仓库，用于验证流水线、产物传递、依赖缓存、矩阵构建，并对比
GitLab CI 与 GitHub Actions 的配置差异。

## 工作流

| 文件 | 验证内容 |
|---|---|
| `ci.yml` | 安装依赖并运行 pytest |
| `artifact.yml` | 保存测试日志；即使测试失败也上传证据 |
| `pipeline.yml` | `build -> test` 跨 job 传递产物 |
| `cache.yml` | 按 `requirements.txt` 缓存 pip 依赖 |
| `matrix.yml` | 在 Python 3.12 和 3.13 上并行测试 |
| `.gitlab-ci.yml` | 基础流水线的 GitLab 对照写法，不在本仓库执行 |

## 已发现的关键差异

1. **产物传递**：GitLab 的 artifacts 可被后续 stage 下载；Actions 跨 job 要显式
   `upload-artifact` 再 `download-artifact`。
2. **上传目录会改变路径层级**：上传 `dist/` 时保存的是目录内容；下载到 `dist`
   后才能保持 `dist/app.txt` 的路径一致。
3. **管道退出码**：`pytest | tee test.log` 默认可能只返回 `tee` 的 0，形成“假绿”；
   Actions 中用 `set -o pipefail` 保留 pytest 的失败码。
4. **缓存目录**：Linux 上 pip 默认缓存目录是 `~/.cache/pip`，不是 `~/cache/pip`。
5. **矩阵配置**：GitLab 使用 `parallel: matrix`，Actions 使用
   `strategy.matrix`；Actions 的 `fail-fast` 控制一个矩阵任务失败后的行为。

## 本地验证

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

当前 `main` 分支的 5 条 GitHub Actions 工作流均应在最近一次提交上通过。
