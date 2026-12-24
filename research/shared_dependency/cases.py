"""Stage 1 cases. Steps follow each study's documented replay order.
Step: (role, kind, target, args, stdout file, stderr file). role S study, C the check under test, B one program that is both,
U upstream producer.
kind m: import module and call run(args); s: run script. Paths are relative to research/ in the named tree."""
M = "main"; ME = "ri-me-01-modeling-excellence-20261221"; CR = "ri-reflection-sufficient-evidence-20261221"; WD = "ri-wd-13-disclosure-memory-20261220"
def m(role, d, mod, out=None, *a): return (role, "m", d + "/" + mod, a, out, None)
def s(role, d, f, out=None, err=None, *a): return (role, "s", d + "/" + f, a, out, err)
A, I, L, R, Q = "assumption_inquiry", "continued_inquiry", "linked_projects", "repair_search", "source_inquiry"
F, P, V = "future_memory", "provenance", "modeling_excellence"
fm = lambda *mods: [m("S", F, x, x + ".txt") if x != "respond" else ("S", "f", F + "/teacher", ("respond",), None, None) for x in mods]
chain = [s("U", V + "/priorities", "study.py", "results.json"), s("U", V + "/imperfect_teacher", "study.py", "results.json"),
         s("U", V + "/self_correction", "study.py", "results.json"), s("U", V + "/self_correction", "format_fault.py", "format.json"), s("U", V + "/hidden_incidence", "discover.py", "results.json")]
def study(step): return ("S",) + step[1:]
SR = P + "/selective_revision"; RQ = [m("S", Q, x, x + ".txt") for x in ("families", "inquiry", "observe", "reversal", "sequence", "witness")]
CASES = {
 "archive_revision/audit": (M, [s("S", "archive_revision", "study.py"), s("S", "archive_revision", "followup.py"), s("C", "archive_revision", "audit.py")], ["archive_revision/prototype.py"]),
 "assumption_inquiry/reference": (M, [m("S", A, "audit", "audit.txt"), m("S", A, "inquire", "inquire.txt"), m("C", A, "reference", "reference.txt")], [A + "/audit.py", A + "/inquire.py"]),
 "assumption_inquiry/check_direct": (M, [m("S", A, "audit", "audit.txt"), m("S", A, "inquire", "inquire.txt"), m("S", A, "synthesis", "synthesis.txt"), m("S", A, "reverse", "reverse.txt"), m("C", A, "check_direct", "check_direct.txt")], [A + "/audit.py", A + "/direct.py", A + "/inquire.py"]),
 "aster_integrated_inquiry/test_inquiry_r2": (M, [s("S", "aster_integrated_inquiry", "demo.py", "replay.json"), s("C", "aster_integrated_inquiry", "test_inquiry_r2.py", "test.json")], ["archive_revision/prototype.py", "archive_revision/archive.json", "aster_integrated_inquiry/demo.py", "aster_integrated_inquiry/inquiry_r2.py"]),
 "aster_meaning/audit": (M, [s("S", "aster_meaning", "study.py"), s("S", "aster_meaning", "transfer.py"), s("C", "aster_meaning", "audit.py")], ["archive_revision/prototype.py", "archive_revision/archive.json"]),
 "continued_inquiry/reference": (M, [m("S", I, "study", "results.txt"), s("C", I, "reference.py", "reference.txt")], ["decision_inquiry/tree.csv", "decision_inquiry/cases.csv", "decision_inquiry/archive.csv"]),
 "continued_inquiry/check_relations": (M, [m("S", I, "study", "results.txt"), m("S", I, "relations", "relations.txt"), m("S", I, "fresh", "fresh.txt"), m("C", I, "check_relations", "relation_check.txt")], ["decision_inquiry/tree.csv", "decision_inquiry/cases.csv", "decision_inquiry/archive.csv"]),
 "distinction_induction/audit": (M, [m("S", "distinction_induction", "experiment", "summary.txt"), s("C", "distinction_induction", "audit.py", "audit.txt")], ["explanation_repair/splits.csv", "structure_discovery/observations.csv"]),
 "future_memory/audit": (M, fm("teacher", "infer", "respond", "memory", "schedule") + [m("C", F, "audit", "audit.txt")], [F + "/infer.py", F + "/memory.py", F + "/teacher.py"]),
 "future_memory/verify_records": (M, fm("teacher", "infer", "respond", "memory", "schedule", "ranked", "arrival", "spare") + [m("C", F, "verify_records", "verify_records.txt")], [F + "/infer.py", F + "/memory.py", F + "/teacher.py"]),
 "linked_projects/reference": (M, [m("S", L, "images", "images.txt"), m("S", L, "forecast", "forecast.txt"), m("C", L, "reference", "reference.txt")], ["decision_inquiry/archive.csv"]),
 "linked_projects/check_memory": (M, [m("S", L, "images", "images.txt"), m("S", L, "memory", "memory.txt"), m("C", L, "check_memory", "check_memory.txt")], ["decision_inquiry/archive.csv"]),
 "linked_projects/check_parents": (M, [m("S", L, "images", "images.txt"), m("S", L, "parents", "parents.txt"), m("C", L, "check_parents", "check_parents.txt", 0)], ["decision_inquiry/archive.csv"]),
 "protected_edits/forecast/verify": (M, [s("S", "protected_edits/forecast", "replay.py", "outcomes.csv", "summary.json"), s("S", "protected_edits/forecast", "audit.py", "second.csv", "second.json"), s("S", "protected_edits/forecast", "boundary.py", "boundary.csv"), s("C", "protected_edits/forecast", "verify.py", "check.json")], ["protected_edits/forecast/" + x for x in ("audit.py", "boundary.py", "forecast.py", "replay.py")]),
 "criterion_repair/audit": (M, [s("B", P + "/criterion_repair", "audit.py", "result.json"), s("S", P + "/criterion_repair", "followup.py", "followup.json")], [P + "/criterion_repair/learn.py"]),
 "evidence_adequacy/audit_evidence": (M, [s("B", P + "/evidence_adequacy", "audit_evidence.py", "receipt.json"), s("S", P + "/evidence_adequacy", "joint_first.py", "joint.json")], [P + "/evidence_adequacy/planner.py"]),
 "memory_questions/check": (M, [s("S", P + "/memory_questions", "writer.py", "results.json"), s("C", P + "/memory_questions", "check.py", "check.json")], [SR + "/key.json"]),
 "reviewer_burden/check": (M, [s("S", P + "/reviewer_burden", "study.py", "results.json"), s("C", P + "/reviewer_burden", "check.py", "check.json")], [P + "/reviewer_burden/study.py", "rule_transfer/adaptive.py", "rule_transfer/adaptive.csv"]),
 "selective_revision/reference": (M, [s("C", SR, "reference.py", "key.json"), s("S", SR, "score.py", "results.json")], ["archive_revision/archive.json"]),
 "selective_revision/score": (M, [s("S", SR, "reference.py", "key.json"), s("B", SR, "score.py", "results.json")], ["archive_revision/prototype.py", SR + "/observe.py", SR + "/policy.py"]),
 "withdrawal_discovery/audit": (M, [s("B", P + "/withdrawal_discovery", "transfer.py", "aster.jsonl", "aster.json")], [P + "/withdrawal_discovery/learner.py"]),
 "relational_gram/test_selective": (M, [m("S", "relational_gram", x, x + ".txt") for x in ("encode", "order", "decode", "graphs")] + [m("C", "relational_gram", "test_selective", "test_selective.txt")], ["relational_gram/" + x for x in ("encode.py", "order.py", "selective.py")]),
 "repair_search/verify_checks": (M, [m("S", R, x, x + ".txt") for x in ("repairs", "enumerate_repairs", "proofs", "recheck")] + [m("C", R, "verify_checks", "verify_checks.txt")], [L + "/images.py", L + "/reference.py", R + "/enumerate_repairs.py", R + "/proofs.py", R + "/recheck.py", R + "/repairs.py", "decision_inquiry/archive.csv"]),
 "repair_search/verify_relations": (M, [m("S", R, x, x + ".txt") for x in ("repairs", "enumerate_repairs", "construct", "relations")] + [m("C", R, "verify_relations", "verify_relations.txt")], [L + "/images.py", L + "/reference.py", R + "/enumerate_repairs.py", "decision_inquiry/archive.csv"]),
 "report_checks/check_retention": (M, [m("S", "report_checks", x, x + ".txt") for x in ("census", "replay", "retain")] + [m("C", "report_checks", "check_retention", "check_retention.txt")], ["report_checks/" + x for x in ("decide.py", "panels.py", "replay.py", "retain.py")] + ["decision_inquiry/archive.csv"]),
 "source_inquiry/audit": (M, RQ[:2] + [m("C", Q, "audit", "audit.txt")], [L + "/reference.py", L + "/patterns.csv", "decision_inquiry/archive.csv"]),
 "source_inquiry/check_observe": (M, RQ[:4] + [m("C", Q, "check_observe", "check_observe.txt")], [L + "/reference.py", L + "/patterns.csv", "decision_inquiry/archive.csv"]),
 "source_inquiry/check_sequence": (M, RQ[:5] + [m("C", Q, "check_sequence", "check_sequence.txt")], [L + "/images.py", L + "/reference.py", Q + "/families.py", Q + "/observe.py", Q + "/sequence.py", "decision_inquiry/archive.csv"]),
 "imperfect_teacher/check": (ME, chain[:1] + [study(chain[1]), s("S", V + "/imperfect_teacher", "boundary.py", "boundary.json"), s("C", V + "/imperfect_teacher", "check.py")], [V + "/priorities/study.py"]),
 "self_correction/check": (ME, chain[:2] + [study(chain[2]), study(chain[3]), s("C", V + "/self_correction", "check.py")], [V + "/priorities/study.py", V + "/imperfect_teacher/study.py"]),
 "hidden_incidence/check": (ME, chain[:4] + [study(chain[4]), s("C", V + "/hidden_incidence", "check.py")], [V + "/priorities/study.py", V + "/imperfect_teacher/study.py", V + "/self_correction/study.py", V + "/self_correction/format_fault.py"]),
 "intervention/check": (ME, chain + [s("S", V + "/intervention", "intervene.py", "results.json"), s("C", V + "/intervention", "check.py")], [V + "/priorities/study.py", V + "/imperfect_teacher/study.py", V + "/self_correction/format_fault.py", V + "/hidden_incidence/discover.py"]),
 "monitoring/check": (CR, [s("S", "conditional_reflection/monitoring", "monitor.py", "results.json"), s("S", "conditional_reflection/monitoring", "monitor.py", "sensitivity.json", None, "--sensitivity"), s("S", "conditional_reflection/monitoring", "audit.py", "audit.json"), s("C", "conditional_reflection/monitoring", "check.py")], ["conditional_reflection/seed.json"]),
 "conditional_disclosure/crosscheck": (WD, [s("S", P + "/conditional_disclosure", "study.py", "results.json"), s("C", P + "/conditional_disclosure", "crosscheck.py")], [P + "/conditional_disclosure/study.py"]),
}
EXCLUDED = {
 "aster_context/audit": "tracer over-report: the named modules serve only the check, never the study, when run",
 "future_memory/controls": "adds controls; does not check the study",
 "selective_revision/controls": "adds controls; does not check the study",
 "protected_edits/forecast/audit": "a revised method, not a check; exercised inside forecast/verify",
 "protected_edits/rollback/reference": "the shared module serves the check only, not the study it checks",
 "assumption_diagnosis/audit": "the known RI-WD-06 case; reserved as the worked example",
 "fixed52_moment_dependency/verify": "needs an external archive that is not in the repository",
}
