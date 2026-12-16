#!/usr/bin/env python3
"""Recompute every headline figure in manuscript Table VI from supplements S1-S3.
Usage: python3 recompute_headlines.py <folder containing S1_*.xlsx, S2_*.xlsx, S3_*.xlsx> [out_dir]
Needs: openpyxl. Writes derived CSVs to out_dir and prints PASS/FAIL per check."""
import sys, glob, csv, os, statistics as st
import openpyxl
src = sys.argv[1]; out = sys.argv[2] if len(sys.argv) > 2 else "."
os.makedirs(out, exist_ok=True)
f = lambda p: glob.glob(os.path.join(src, p))[0]
ok = True
def check(name, got, want, tol=0.05):
    global ok
    good = abs(got - want) <= tol if isinstance(want, float) else got == want
    ok &= good
    print(f"{'PASS' if good else 'FAIL'}  {name}: got {got} expected {want}")
def w(name, header, rows):
    with open(os.path.join(out, name), "w", newline="") as fh:
        c = csv.writer(fh); c.writerow(header); c.writerows(rows)

# S1: coverage (Pass-only numerator). Team C uses auditor consensus ("Overall" column).
ws = openpyxl.load_workbook(f("S1_*.xlsx"))["Team Assessments"]
rows = [[c.value for c in r] for r in ws.iter_rows(min_row=5, max_row=51)]
assert len(rows) == 47 and [r[0] for r in rows] == list(range(1, 48))
w("S1_team_item_scores.csv", ["item", "category", "checklist_item", "team_A", "team_B", "team_C_consensus", "overall_worst_of_teams"],
  [[r[0], r[1], r[2], r[3], r[4], r[5], r[7]] for r in rows])
cols = {"A": 3, "B": 4, "C": 5}  # Team C column holds the auditor-consensus status
tot = [0, 0, 0]; cov = []
for t, i in cols.items():
    v = [r[i] for r in rows]; p, pa, fl = v.count("Pass"), v.count("Partial"), v.count("Fail")
    cov.append([t, 47, p, pa, fl, round(100 * p / 47, 1)])
    tot = [tot[0] + p, tot[1] + pa, tot[2] + fl]
w("derived_coverage_by_team.csv", ["team", "items", "pass", "partial", "fail", "strict_pass_pct"], cov + [["All", 141, *tot, round(100 * tot[0] / 141, 1)]])
check("Team A Pass", cov[0][2], 45); check("Team B Pass", cov[1][2], 47); check("Team C consensus Pass", cov[2][2], 40)
check("Team C consensus Partial", cov[2][3], 7); check("Team C consensus Fail", cov[2][4], 0)
check("Pooled Pass", tot[0], 132); check("Pooled strict coverage %", round(100 * tot[0] / 141, 1), 93.6)
log = openpyxl.load_workbook(f("S1_*.xlsx"))["Revision Log"]
fixed = [(r[1], r[2], r[3]) for r in log.iter_rows(values_only=True) if r[0] == "Team Assessments" and r[1] in ("F34", "F48", "F51")]
check("Team C Fail->Partial reconciliations logged (items 30, 44, 47)", len(fixed), 3)
check("Items at those rows", [rows[i][0] for i in (29, 43, 46)] == [30, 44, 47], True)

# S2: phase table sums, 24-record sample
wb = openpyxl.load_workbook(f("S2_*.xlsx")); ws = wb["Anonymised Cycle Times"]
ph = {}; sample = []
for r in ws.iter_rows(values_only=True):
    if r[0] and str(r[0]).startswith("F-") and r[5] is not None: sample.append(list(r[:10]))
    if r[0] in ("Discovery and Strategy", "Requirements and SRS", "Architecture and SAD", "Hazard Analysis", "Detailed Design / SDD",
                "Implementation", "Testing and Evaluation", "Compliance Documentation", "Release"): ph[r[0]] = r[1:4]
num = lambda x: x if isinstance(x, (int, float)) else 0
sums = [round(sum(num(v[i]) for v in ph.values()), 1) for i in range(3)]
w("S2_phase_means.csv", ["phase", "scrum_days", "ai_factory_no_casl_days", "casl_days"], [[k, *v] for k, v in ph.items()])
w("S2_feature_sample_24.csv", ["feature_id", "team", "safety_class", "inception", "release_candidate", "total_days", "srs_gate_days", "sad_gate_days", "ha_gate_days", "domain"], sample)
check("Phase sum Scrum", sums[0], 85.3); check("Phase sum AI factory (SDD excluded)", sums[1], 16.3); check("Phase sum CASL", sums[2], 20.3)
check("Reduction CASL vs Scrum %", round(100 * (85.3 - 20.3) / 85.3, 1), 76.2); check("Reduction AI factory vs Scrum %", round(100 * (85.3 - 16.3) / 85.3, 1), 80.9)
tdays = [s[5] for s in sample]; check("Sample n", len(tdays), 24)
check("Sample mean", round(st.mean(tdays), 3), 22.225, 0.0005); check("Sample median", round(st.median(tdays), 2), 22.45, 0.005)
print("INFO  Sample mean 22.225 does NOT reproduce the 20.3-day aggregate (stated in manuscript Sec. V-B and VIII).")

# S3: acceptance
ws = openpyxl.load_workbook(f("S3_*.xlsx"))["CASL Agent Acceptance Rates"]
agents = []; log = []
for r in ws.iter_rows(values_only=True):
    if r[0] and str(r[0]).endswith(("Agent", "Recorder")) and isinstance(r[1], int): agents.append(list(r[:6]))
    if r[0] and str(r[0]).startswith("DISP-"): log.append(list(r[:8]))
w("S3_acceptance_by_agent.csv", ["agent", "outputs", "accepted_no_minor", "major_revision", "rejected", "acceptance_pct_reported"], agents)
w("S3_disposition_log_40.csv", ["record_id", "agent", "team", "output_type", "review_date", "disposition", "revision_notes", "reviewer_role"], log)
O, A, M, R = (sum(a[i] for a in agents) for i in (1, 2, 3, 4))
check("Outputs", O, 467); check("Accepted", A, 402); check("Major", M, 54); check("Rejected", R, 11); check("Acceptance %", round(100 * A / O, 1), 86.1)
for a in agents: check(f"{a[0]} acceptance %", round(100 * a[2] / a[1], 1), float(a[5]))
check("Log records", len(log), 40)
print("\nALL CHECKS PASSED" if ok else "\nSOME CHECKS FAILED"); sys.exit(0 if ok else 1)
