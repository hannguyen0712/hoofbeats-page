from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# fill these in before publishing
PAPER_URL = ""
VIDEO_URL = ""
CODE_URL = ""
DEMO_URL = ""

ASSETS = Path(__file__).parent / "assets"
DARK = "#111111"
MID = "#6B6B6B"
LIGHT = "#BDBDBD"

st.set_page_config(page_title="Hoofbeats Oncology", layout="centered")


def html(s):
    st.markdown("\n".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)


def figure(name, caption):
    path = ASSETS / name
    if path.exists():
        st.image(str(path), caption=caption)


html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap');
#MainMenu, footer, header[data-testid="stHeader"], [data-testid="stToolbar"],
[data-testid="stDecoration"], .stAppDeployButton {display: none !important;}
.block-container {max-width: 860px; padding-top: 3rem; padding-bottom: 4rem;}
h1, h2, h3, .title {font-family: 'Source Serif 4', Georgia, serif !important; font-weight: 600 !important;}
h2 {border-bottom: 1px solid #E5E5E5; padding-bottom: .4rem; margin-top: 2.5rem !important;}
.head {text-align: center; margin-bottom: 2rem;}
.title {font-size: 2.3rem; line-height: 1.2; margin: 0 0 1rem;}
.authors {font-size: 1rem; margin: 0;}
.affil {color: #6B6B6B; font-size: .92rem; margin: .3rem 0 0;}
.links {margin-top: 1rem; font-size: .95rem;}
.links a {color: inherit; margin: 0 .6rem;}
.links span {color: #B0B0B0; margin: 0 .6rem;}
.kpi {border-top: 1px solid #111; padding-top: .6rem;}
.kpi .v {font-family: 'Source Serif 4', serif; font-size: 1.6rem;}
.kpi .l {font-size: .85rem; color: #6B6B6B; line-height: 1.4;}
.foot {text-align: center; color: #8A8A8A; font-size: .85rem; margin-top: 3rem;}
</style>
""")

authors = [
    ("Han Nguyen", True), ("Anushree Bhure", True), ("Deepanjali Thota", True),
    ("Kumar Satvik Chaudhary", True), ("Varshan Reddy Mallipeddi", True),
    ("Manan Choudhary", True), ("Vivek Gupta", False),
]
authors_html = ", ".join(f"{n}{'<sup>*</sup>' if eq else ''}" for n, eq in authors)


def link(label, url):
    return f'<a href="{url}" target="_blank">{label}</a>' if url else f"<span>{label}</span>"


links_html = "".join(link(l, u) for l, u in [
    ("Paper", PAPER_URL), ("Video", VIDEO_URL), ("Code", CODE_URL), ("Demo", DEMO_URL),
])

html(f"""
<div class="head">
<div class="title">Hoofbeats Oncology: Evidence-Checked Decision Support for Hereditary Cancer Referral</div>
<p class="authors">{authors_html}</p>
<p class="affil">Arizona State University</p>
<p class="affil"><sup>*</sup>Equal contribution</p>
<div class="links">{links_html}</div>
</div>
""")

figure("fig1_interface.png", "Figure 1. The Hoofbeats Oncology interface on a published Carney complex case.")

st.header("Abstract", anchor="abstract")
st.markdown(
    "A patient's cancer can be the first sign of an inherited syndrome that also puts their relatives at risk, "
    "yet most carriers of hereditary cancer syndromes are never referred for genetic testing because the clues "
    "are scattered across the chart. We present Hoofbeats Oncology, an interactive system that helps clinicians "
    "reach a referral decision they can defend and a workup they can act on. It reads notes into source-linked, "
    "editable findings and pedigrees; ranks 8,465 rare diseases including 304 cancer predisposition syndromes; "
    "names the published criterion behind each referral; explains candidates in checked sentences; suggests "
    "tumor tests and germline genes; and interprets results through relative testing and surveillance. On 1,587 "
    "unseen case reports, it referred 50.5% of patients with a syndrome (sensitivity) at 90.5% specificity "
    "(meaning, only one in ten patients without a syndrome would be sent for review). A 7B language model "
    "referred a similar share of syndrome patients (53.1%) but sent one in six other patients for review "
    "(83.3% specificity, more false referral). Pedigree and tumor-age evidence raised top-three Li-Fraumeni "
    "recall in 890 TP53 carriers from 25.4% to 41.0%. The checks removed all 601 planted errors in "
    "explanations, and only one of 455 model-written sentences shown for held-out patients was unsupported."
)

kpis = [
    ("50.5% / 90.5%", "Referral sensitivity / specificity on 1,587 unseen case reports"),
    ("8,465", "Rare diseases ranked, including 304 cancer predisposition syndromes"),
    ("25.4% → 41.0%", "Top-3 Li-Fraumeni recall in 890 TP53 carriers"),
    ("601 / 601", "Planted explanation errors removed"),
]
for col, (v, l) in zip(st.columns(4), kpis):
    with col:
        html(f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>')

st.header("Motivation", anchor="motivation")
st.markdown(
    "About one in eight adults with cancer carries a pathogenic germline variant, and finding it changes their "
    "treatment, their screening for new cancers, and their relatives' chance to be tested before they get sick. "
    "Yet only 6.8% of patients diagnosed from 2013 to 2019 in a population-based study received germline testing. "
    "The evidence is usually already in the chart, spread across a pathology report, an earlier note and a "
    "family history. Existing tools check eligibility criteria but stop at *refer or not*.\n\n"
    "Referral does not need a confident diagnosis. In a published MEN2A case, a pheochromocytoma alone meets a "
    "testing criterion while MEN2A ranks eighth, and once referred, a germline panel tests many syndromes at once. "
    "Hoofbeats Oncology therefore makes referral its main output, names the published criterion behind it, and "
    "uses the ranked differential to explain that decision and choose the genes to test."
)

st.header("System", anchor="system")
st.graphviz_chart("""
digraph {
rankdir=LR; bgcolor="transparent"; nodesep=0.25; ranksep=0.35;
node [shape=box style="filled" fillcolor="white" color="#9A9A9A" fontname="Helvetica" fontsize=10 fontcolor="#111111"];
edge [color="#8A8A8A" arrowsize=0.6];
subgraph cluster_1 { label="1. Read the chart"; fontname="Helvetica"; fontsize=10; color="#D0D0D0";
  note [label="Clinical note"]; img [label="Images"]; fam [label="Family history"];
  reader [label="Rules reader"]; vis [label="Image describer"]; rec [label="Case record"]; }
subgraph cluster_2 { label="2. Rank and refer"; fontname="Helvetica"; fontsize=10; color="#D0D0D0";
  rank [label="Combined score"]; ref [label="Referral policy"]; ddx [label="Differential"]; tier [label="Referral tier"]; }
subgraph cluster_3 { label="3. Explain, test, reassess"; fontname="Helvetica"; fontsize=10; color="#D0D0D0";
  exp [label="Checked explanations"]; tests [label="Tumor test, gene panel"]; res [label="Result"]; }
note -> reader; fam -> reader; img -> vis; reader -> rec; vis -> rec;
rec -> rank; rec -> ref; rank -> ddx; ref -> tier;
ddx -> exp; ddx -> tests; tier -> tests; tests -> res; res -> rank [style=dashed];
}
""")
figure("fig2_pipeline.png", "Figure 2. Hoofbeats Oncology on the walkthrough patient.")

st.subheader("Chart to evidence")
st.markdown(
    "A rules-based reader matches HPO terms and synonyms, separates present, negated and uncertain findings, and "
    "keeps the source span for inspection. It recognizes selected tumor test results such as mismatch-repair "
    "deficiency and SDHB loss. A relative's tumor goes into the pedigree with relationship, family side and age at "
    "diagnosis. Uncertain mentions stay outside the score, and the reviewer can correct any extraction before rescoring."
)

st.subheader("Syndrome ranking")
st.markdown("The differential holds out any supplied gene and scores 8,465 OMIM entries:")
st.latex(r"S_d = L_d + 48\,G_d + 48\,C_d + 4\,A_d + 8\,P_d")
st.dataframe(pd.DataFrame({
    "Term": ["L_d", "G_d", "C_d", "A_d", "P_d"],
    "Weight": [1, 48, 48, 4, 8],
    "Description": [
        "LIRICAL-style likelihood ratio fit of present and absent findings, with relatives weighted by kinship",
        "Information-content-weighted Jaccard similarity to the disease HPO profile",
        "Similarity to the closest eligible published case in Phenopacket Store",
        "Tumor type and age vs published carrier risks (TP53, Lynch genes, BRCA1/2)",
        "Pattern of affected relatives vs published carrier risks",
    ],
}), hide_index=True)
st.caption(
    "Retrieval excludes cases from the same article as the input, and scoring excludes annotations supported only by that article."
)

st.subheader("Referral policy")
st.dataframe(pd.DataFrame({
    "Tier": ["Refer", "Consider Genetics Review", "Low"],
    "Condition": [
        "An implemented criterion is met: family history, tumor test results, tumor-testing guidelines, "
        "whole-patient patterns, or PREMM5 ≥ 2.5%",
        "No criterion met; base ranker's softmax share on cancer predisposition entries ≥ 0.85",
        "No criterion met; share < 0.85",
    ],
}), hide_index=True)

st.subheader("Checked explanations")
st.markdown(
    "Each explanation sentence cites numbered items from an evidence record of patient findings and disease "
    "annotations. Eight rule-based checks verify every sentence before display:\n\n"
    "1. Cited items exist.\n"
    "2. A finding's status is kept, so an unmentioned finding is never stated as absent.\n"
    "3. The cited finding is named.\n"
    "4. Numbers match.\n"
    "5. Evidence against is not used as support.\n"
    "6. Nothing is overclaimed.\n"
    "7. Nothing rests on the case's own article.\n"
    "8. No uncited finding, tumor, disease or gene is added.\n\n"
    "Three repairs fix slips that leave the claim intact (a misspelled finding, a citation to the wrong patient "
    "item, an extra citation), and the repaired sentence is checked again."
)

st.subheader("Tests and results")
st.markdown(
    "Tests are drawn from a catalog of 741, with a noisy-OR estimate of each test's chance of a positive result, "
    "and ordered by expected information per unit of burden. Tumor tests come first, then a multigene panel with "
    "the leading syndrome's genes first. A pathogenic variant leads to relative testing and surveillance; a VUS is "
    "recorded but not acted on; a negative panel lowers the gene's diseases without ruling them out. Image findings "
    "enter at reduced reliability and never meet a referral criterion on their own."
)

st.header("Walkthrough", anchor="walkthrough")
st.markdown(
    "A development-set case from a published Li-Fraumeni series. The patient presented with a malignant phyllodes "
    "tumor at 28 and later developed invasive breast carcinoma, a spindle cell sarcoma and uterine leiomyosarcoma. "
    "Her daughter had rhabdomyosarcoma at three. Syndrome names and gene symbols are masked, and the source "
    "publication is excluded during scoring.\n\n"
    "1. **Findings.** Each patient tumor links to its source text; the daughter's sarcoma appears separately in the "
    "family history.\n"
    "2. **Referral.** The card shows Refer under the Chompret criterion (breast cancer before 31), with an NCCN-style "
    "breast cancer rule as a second reason and TP53 and CHEK2 among candidate genes.\n"
    "3. **Differential.** Li-Fraumeni is first in the combined ranking and fifth without the tumor-age and pedigree terms.\n"
    "4. **Editing the evidence.** Removing the patient's age changes the tier to Consider while Li-Fraumeni stays "
    "first; removing both her age and the daughter's history moves Li-Fraumeni to fourth."
)

st.header("Results", anchor="results")
st.caption(
    "Fresh set: 392 syndrome reports (27 syndromes) and 1,195 other tumor reports, run once under fixed settings. "
    "TP53 cohort: 890 germline carriers from 714 held-out families in the NCI TP53 Database R21."
)

tab1, tab2, tab3, tab4 = st.tabs(["Referral", "Ranking", "By syndrome", "Explanation checks"])

with tab1:
    ops = pd.DataFrame({
        "Policy": [
            "Tumor-testing guidelines", "+ tumor test results", "+ family-history criteria",
            "+ whole-patient criteria = Refer", "+ syndrome share = Refer or Consider",
            "Earlier flag (share ≥ 1.4%)", "Estimated yield ≥ 20%", "Qwen2.5-7B alone",
        ],
        "Sensitivity": [17.6, 18.9, 22.4, 50.5, 57.7, 76.5, 30.4, 53.1],
        "Specificity": [95.1, 95.1, 95.1, 90.5, 87.1, 35.5, 91.3, 83.3],
        "Group": ["Published rules"] * 3 + ["Hoofbeats tiers"] * 2 + ["Alternative thresholds"] * 2 + ["Language model"],
        "Label": ["", "", "Published rules", "Refer", "Refer or Consider", "Earlier flag", "Yield ≥ 20%", "Qwen2.5-7B"],
    })
    groups = ["Published rules", "Hoofbeats tiers", "Alternative thresholds", "Language model"]
    base = alt.Chart(ops).encode(
        x=alt.X("Specificity:Q", title="Specificity (%)", scale=alt.Scale(domain=[30, 100])),
        y=alt.Y("Sensitivity:Q", title="Sensitivity (%)", scale=alt.Scale(domain=[0, 85])),
    )
    pts = base.mark_point(size=90, filled=True).encode(
        color=alt.Color("Group:N", title=None, legend=alt.Legend(orient="bottom"),
                        scale=alt.Scale(domain=groups, range=[LIGHT, DARK, MID, MID])),
        shape=alt.Shape("Group:N", scale=alt.Scale(domain=groups, range=["circle", "circle", "square", "triangle"])),
        tooltip=["Policy", "Sensitivity", "Specificity"],
    )
    labels = base.mark_text(align="left", dx=8, dy=-6, fontSize=11, color=DARK).encode(text="Label:N")
    st.altair_chart((pts + labels).properties(height=340))
    st.dataframe(ops[["Policy", "Sensitivity", "Specificity"]], hide_index=True)
    st.markdown(
        "Against the language model, Refer had similar sensitivity (50.5% vs 53.1%; difference −2.6 points, 95% CI "
        "−14.3 to +9.5; p = 0.45) and higher specificity (90.5% vs 83.3%; +7.2, +4.7 to +9.7; p < 0.001). The two "
        "disagreed on 144 syndrome reports, so the model flagged different patients rather than a subset."
    )

with tab2:
    t1 = pd.DataFrame([
        ["All syndrome reports (n = 392)", "Neither term", 61.0, 74.5, 87.0],
        ["All syndrome reports (n = 392)", "Both terms", 64.5, 77.3, 87.2],
        ["Li-Fraumeni, Lynch and HBOC (n = 29)", "Neither term", 13.8, 34.5, None],
        ["Li-Fraumeni, Lynch and HBOC (n = 29)", "Both terms", 58.6, 75.9, None],
        ["NCI TP53 carriers (n = 890)", "Neither term", 16.0, 25.4, 81.1],
        ["NCI TP53 carriers (n = 890)", "Tumor type and age", 20.8, 33.1, 84.5],
        ["NCI TP53 carriers (n = 890)", "Pedigree", 21.6, 35.5, 83.6],
        ["NCI TP53 carriers (n = 890)", "Both terms", 26.0, 41.0, 86.2],
    ], columns=["Cohort", "Evidence", "Top-1", "Top-3", "Top-10"])
    order = ["Neither term", "Tumor type and age", "Pedigree", "Both terms"]
    tp53 = t1[t1.Cohort.str.startswith("NCI")].melt(
        id_vars="Evidence", value_vars=["Top-1", "Top-3", "Top-10"], var_name="Cutoff", value_name="Recall"
    )
    st.altair_chart(
        alt.Chart(tp53).mark_bar().encode(
            x=alt.X("Cutoff:N", title=None, axis=alt.Axis(labelAngle=0)),
            xOffset=alt.XOffset("Evidence:N", sort=order),
            y=alt.Y("Recall:Q", title="Li-Fraumeni recall in TP53 carriers (%)", scale=alt.Scale(domain=[0, 100])),
            color=alt.Color("Evidence:N", sort=order, title=None, legend=alt.Legend(orient="bottom"),
                            scale=alt.Scale(domain=order, range=["#D9D9D9", "#A6A6A6", MID, DARK])),
            tooltip=["Evidence", "Cutoff", "Recall"],
        ).properties(height=320)
    )
    st.dataframe(t1, hide_index=True)
    st.markdown(
        "On the fresh reports, the two terms put 14 more cases at rank one with no losses (exact McNemar p < 0.001). "
        "Among TP53 carriers with an affected relative, top-3 recall rose from 30.8% to 59.4% (n = 426)."
    )

with tab3:
    t5 = pd.DataFrame([
        ["NF1", 110, 75, 81, 45], ["Tuberous sclerosis", 82, 88, 91, 71], ["Gorlin", 41, 54, 68, 37],
        ["VHL", 28, 50, 61, 75], ["MEN1", 26, 65, 85, 73], ["Lynch", 24, 62, 83, 79],
        ["FAP", 16, 12, 38, 69], ["Xeroderma pigmentosum", 11, 18, 45, 36], ["Peutz–Jeghers", 10, 50, 70, 60],
        ["Birt–Hogg–Dubé", 9, 44, 100, 89], ["Fanconi anemia", 6, 33, 67, 17],
    ], columns=["Syndrome", "n", "Top-1", "Top-3", "Flagged"])
    metric = st.radio("Metric", ["Top-3", "Top-1", "Flagged"], horizontal=True)
    st.altair_chart(
        alt.Chart(t5).mark_bar(color=DARK).encode(
            y=alt.Y("Syndrome:N", sort="-x", title=None),
            x=alt.X(f"{metric}:Q", title=f"{metric} (%)", scale=alt.Scale(domain=[0, 100])),
            tooltip=["Syndrome", "n", "Top-1", "Top-3", "Flagged"],
        ).properties(height=360)
    )
    st.caption(
        "Top-1 and Top-3 are family-level recall; Flagged is the share in either upper referral tier. "
        "Sixteen syndromes with four or fewer reports each are omitted."
    )

with tab4:
    st.dataframe(pd.DataFrame({
        "Method": ["No checks", "General checks", "DeBERTa-v3 NLI", "Oncology checks"],
        "Valid kept": ["181/181"] * 4,
        "Errors rejected": ["0/601", "457/601", "361/601", "601/601"],
    }), hide_index=True)
    st.caption("782 constructed sentences from 16 held-out patients, each erroneous sentence with one perturbation.")
    st.dataframe(pd.DataFrame({
        "Held-out patients (20)": [
            "Sentences written", "Unsupported as written", "Unsupported removed",
            "Supported removed", "Unsupported among shown",
        ],
        "Qwen2.5-7B": ["294", "9", "9", "6", "0/279"],
        "Phi-3.5-mini": ["242", "59", "58", "8", "1/176"],
    }), hide_index=True)
    st.caption("Model-written sentences for the top two candidates, labelled blind to the checks.")

st.header("Limitations", anchor="limitations")
st.markdown(
    "Published reports favor documented and unusual cases, and their title labels leave germline status uncertain "
    "in the comparison group. The test set holds only four hereditary breast and ovarian cancer reports and one "
    "Li-Fraumeni report, so Li-Fraumeni ranking is evaluated in the TP53 cohort. The family rules approximate "
    "selected guidelines, and the estimated yield has yet to be calibrated on clinic patients. Referral agreement, "
    "usability and the effect of test suggestions on decisions remain unmeasured. This is a research prototype and "
    "requires clinical validation before any use in patient care."
)

st.header("Citation", anchor="citation")
st.code(
    """@misc{nguyen2026hoofbeats,
  title  = {Hoofbeats Oncology: Evidence-Checked Decision Support for Hereditary Cancer Referral},
  author = {Nguyen, Han and Bhure, Anushree and Thota, Deepanjali and Chaudhary, Kumar Satvik and
            Mallipeddi, Varshan Reddy and Choudhary, Manan and Gupta, Vivek},
  year   = {2026},
  note   = {Arizona State University}
}""",
    language="bibtex",
)

html('<div class="foot">Arizona State University. Code released under GPLv3.</div>')