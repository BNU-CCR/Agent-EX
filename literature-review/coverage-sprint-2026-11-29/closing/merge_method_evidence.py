"""Append the closing evidence layer; preserve every baseline ID and tier."""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POOL = ROOT.parents[1] / "data/method_breadth_candidates_2026-11-29.csv"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def write(path, fields, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def true(value):
    return str(value).lower() in {"true", "yes", "1"}


def main():
    old_fields, pool = read(POOL)
    _, ab_rows = read(ROOT / "ab/ab22_minimal_evidence.csv")
    _, c_rows = read(ROOT / "c/c37_triage.csv")
    ab = {x["pool_id"]: x for x in ab_rows}
    c = {x["pool_id"]: x for x in c_rows}
    assert len(ab) == 22 and len(c) == 37 and not set(ab).intersection(c)
    assert {x["pool_id"] for x in pool if x["tier"] in {"A", "B"}} == set(ab)
    assert {x["pool_id"] for x in pool if x["tier"] == "C"} == set(c)
    fields = [x for x in old_fields if not x.startswith("closing_")]
    new_fields = ["closing_confirmation_status", "closing_confirmed_tier", "closing_method_subtype",
                  "closing_interaction", "closing_method_purpose", "closing_empirical_role",
                  "closing_evidence_location", "closing_reading_level", "closing_evidence_urls",
                  "closing_pending", "closing_c_group", "closing_map_status", "closing_map_eligible"]
    for row in pool:
        baseline = {key: row.get(key, "") for key in fields}
        row.clear()
        row.update(baseline)
        row.update({key: "" for key in new_fields})
        row["closing_map_eligible"] = False
        if row["pool_id"] in ab:
            x = ab[row["pool_id"]]
            supported = x["confirmation_status"] == "method_confirmed_minimum_evidence"
            row.update(closing_confirmation_status=x["confirmation_status"], closing_confirmed_tier=x["confirmed_tier"],
                       closing_method_subtype=x["method_object"], closing_interaction=x["inter_agent_interaction"],
                       closing_method_purpose=x["method_purpose"], closing_empirical_role=x["human_empirical_data_role"],
                       closing_evidence_location=x["evidence_location"], closing_reading_level=x["reading_level"],
                       closing_evidence_urls=x["evidence_urls"], closing_pending=x["pending_items"],
                       closing_map_status="method_use_supported" if supported else "pending_abstract",
                       closing_map_eligible=supported)
        elif row["pool_id"] in c:
            x = c[row["pool_id"]]
            eligible = true(x["method_map_eligible"])
            background = x["triage_group"] == "一般AI/学科背景"
            row.update(closing_confirmation_status=x["decision_status"], closing_confirmed_tier="C",
                       closing_method_subtype=x["actual_method"], closing_interaction=x["interaction_if_any"],
                       closing_method_purpose=x["method_map_use"], closing_empirical_role=x["human_empirical_role_if_visible"],
                       closing_evidence_location=x["location"], closing_reading_level=x["evidence_level"],
                       closing_evidence_urls=x["source_url"], closing_pending=x["unresolved"],
                       closing_c_group=x["triage_group"], closing_map_eligible=eligible,
                       closing_map_status="method_map_supported" if eligible else ("background_only" if background else "pending_method_or_date"))
        else:
            row.update(closing_confirmation_status="boundary_not_reassessed_this_round", closing_map_status="boundary")
    assert len(pool) == 219
    evidence = [x for x in pool if x["tier"] != "D"]
    assert len(evidence) == 59
    write(POOL, fields + new_fields, pool)
    write(ROOT / "method_evidence_59.csv", fields + new_fields, evidence)
    summary = dict(as_of="2026-11-29", baseline_pool=219, baseline_A=13, baseline_B=9, baseline_C=37,
                   AB_statuses=dict(Counter(x["confirmation_status"] for x in ab_rows)),
                   C_groups=dict(Counter(x["triage_group"] for x in c_rows)),
                   map_usable=sum(true(x["closing_map_eligible"]) for x in evidence),
                   pending=sum(x["closing_map_status"].startswith("pending") for x in evidence),
                   background=sum(x["closing_map_status"] == "background_only" for x in evidence),
                   baseline_tiers_unchanged=True, master_inclusion_unchanged=True,
                   unit_note="材料及用途证据，非独立模型、实验数或验证通过数；AB已确认项也可能含未知字段")
    assert summary["map_usable"] + summary["pending"] + summary["background"] == 59
    (ROOT / "method_confirmation_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# 方法谱系收尾：从候选词到可用证据", "", "2026-11-29。原A13/B9/C37的ID和分层保留；新增用途、互动、经验资料角色、证据位置及待核字段。", "",
             f"59项中，{summary['map_usable']}项可用于本版方法谱系（包括模型、评价和议程），{summary['pending']}项仍待核，{summary['background']}项一般背景另置。这不是43个独立模型或验证研究。", "",
             "|谱系|可用材料说明|证据责任|", "|---|---|---|",
             "|主体互动与机制|规则ABM、演化博弈仿真、广播扩散及公开／私人意见模型|主体间互动、过程表示和理论用途分别说明；NetLogo或simulation词不单独认证ABM|",
             "|模型示例与方法教学|IJBC primer展示模型构造和方法论组织|教学示例不是相对基线的效用评价，也不授权所有新模型免验证|",
             "|经验建模与反事实|MAC疫苗信息ABM、ICS调查初始化、TPC实验资料建模|真实资料可能用于构建／初始化／参数化；不能一律称独立外部验证或现实政策因果识别|",
             "|合成参与者与表征|真人实验复刻、调查／职业文化参照、专家材料效标及AI角色访谈|原B9不等9项真人替代基准；AI访谈揭示表征偏差，IPCC报告效标不是配对真人样本|",
             "|形式化但非多主体|JoC个体DDM、消息差异方程、SIR增长、认知逻辑、微观福利模型|个体选择、聚合动力学和主体互动是不同表示层；JoC DDM以三项决策实验作参照|",
             "|方法议程／综述|评价守则、偏差、开放报告、研究治理等|可用于提出责任与问题，不作为模型效果或验证通过的实证证据|", "",
             "正式摘要仍不足的AB三项是新闻大学ABM沉默螺旋、现代传播糖域知沟、新闻大学思维链模拟民意；C另三项方法或首发日期待核。全部留线索，不填默认，也不强行进入已确认方法地图。", "",
             "[59项证据表](method_evidence_59.csv)｜[AB22六项证据](ab/ab22_minimal_evidence.csv)｜[C37分流](c/c37_triage.csv)｜[按用途分组的期刊](journals/JOURNAL_PRIORITIES_BY_USE.md)。"]
    (ROOT / "METHOD_MAP_CLOSING.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
