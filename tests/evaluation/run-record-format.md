# 真实业务评测执行记录格式

将真实 Agent 运行结果保存为 JSON 文件，并通过以下命令检查记录完整性：

```bash
python scripts/validate_evaluation.py --results tests/evaluation/results.json
```

## 记录格式

```json
{
  "runs": [
    {
      "run_id": "run-001",
      "case_id": "TECH-L2",
      "status": "PASS",
      "skill_commit": "实际执行的 Skill commit SHA",
      "model": "模型名称与版本",
      "host": "实际宿主及版本",
      "executed_at": "2026-12-16T12:00:00Z",
      "protocol_mode": "THREE_ROUND",
      "rounds_completed": 3,
      "actual_document_type": "TECHNICAL_SOLUTION",
      "actual_level": "L2",
      "actual_template": "L2-standard-solution",
      "scores": {
        "correctness_and_sources": 2,
        "business_or_domain_coverage": 2,
        "verifiability": 2,
        "consistency_and_traceability": 2,
        "conciseness_and_fit": 1
      },
      "open_blockers": [],
      "evidence": {
        "transcript": "records/TECH-L2-transcript.md",
        "final_artifact": "artifacts/TECH-L2-solution.md"
      }
    }
  ]
}
```

- `status` 允许 `NOT_RUN`、`PASS`、`FAIL`、`BLOCKED`。
- 只有真实执行并保存逐轮对话和最终产物，才可登记为 PASS。
- PASS 的 `protocol_mode` 必须匹配基准案例预期：`THREE_ROUND` 要求 `rounds_completed=3`；`USER_AUTHORIZED_SKIP` 要求 `rounds_completed=0` 并在 `evidence.skip_authorization` 提供可定位的用户授权证据。两种模式均须五维评分不低于 9/10、无未解决 BLOCKER，并记录 Skill commit、模型、宿主和模板路由。
- `evidence` 字段必须指向可供人工复核的实际记录；授权跳过案例必须额外提供 `skip_authorization`。只填路径字符串并不代表证据内容已被自动审阅。
- 该校验器只检查基准结构和记录完整性，不会运行 Agent，也不会自动判断文档专业质量。
- 不要将 NOT_RUN 案例从分母中删除；汇总时同时报告计划数、执行数和通过数。
