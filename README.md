# ci-demo
GitHub Actions 练习仓库，用于对比 GitLab CI 与 GitHub Actions 的不同。

## 内容
- `test_calculator.py`：简单的加法函数与测试
- `.github/workflows/ci.yml`： pytest
- `.github/workflows/artifact.yml`：测试日志上传 artifact
- `.gitlab-ci.yml`：同功能的 GitLab CI 对着写

## 不同点
1. GitLab 的 artifacts 对后续 stage 自动可见；Actions 跨 job 要 upload 再 download
2. GitLab 的 only/except 与 Actions 的 if 语义不完全等价
3. `parallel: matrix` vs `strategy.matrix`
