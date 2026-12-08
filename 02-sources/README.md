# 02-sources — 只读来源层

本目录保存进入系统的原始来源。**只追加，不改写、不删除。**

---

## 结构

```text
02-sources/
├── registry.yml          来源总登记（doc-id、标题、路径、状态）
└── <doc-id>/
    ├── manifest.json     来源身份、版本、hash、语言
    ├── original/         原始资产（PDF、网页存档）
    ├── extracted/        MinerU 提取 JSON（按章）
    ├── images/           正文图片，供 full.md 链接解析
    ├── full.md           第 1 章规范化正文
    └── full-ch02.md      第 2 章规范化正文
```

## doc-id

按 `01-rules/domain/naming.md`：

```text
YYYY-author-keyword
web-YYYY-keyword
note-YYYY-keyword
```

## 规则

1. 登记时计算 `source_assets` 逐文件 SHA-256；指纹模式为 `text_crlf_to_lf_v1`（只把 Git checkout 的 CRLF 规范为 LF，编码、BOM 和其他字节保持敏感）。
2. 来源变化后，处理包的有效状态自动转为 `reopened_source_drift`，不覆盖历史工件。
3. 不用脚本改写原文；OCR、清洗结果作为派生物记录在 `04-processing/`，不替换原文。
4. 网页来源同时保存 URL、访问日期与离线快照；有链接不等于当次访问成功。
