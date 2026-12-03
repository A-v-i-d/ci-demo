# ci-demo
1. 基础测试：GitLab 用 stages+script，Actions 用 on+steps.run
2. 产物上传：GitLab 的 artifacts 后续 job 自动可见；Actions 要 upload 再 download，两步
3. 多版本：GitLab 是 parallel: matrix，Actions 是 strategy.matrix
4. 条件触发：GitLab 的 only/except 和 Actions 的 if 语义不完全等价
