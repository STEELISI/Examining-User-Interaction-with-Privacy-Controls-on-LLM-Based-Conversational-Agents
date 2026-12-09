import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.genmod.cov_struct import Exchangeable


GEE_TERMS = [
    "gender_female",
    "education_less_bachelor",
    "education_great_bachelor",
    "platform_gemini",
    "platform_claude",
    "usage_freq_weekly",
    "usage_freq_monthly",
    "usage_duration_less_12_months",
    "usage_duration_less_6_months",
    "age",
    "num_platforms_used",
]


def get_available_terms(df):
    item_terms = [col for col in df.columns if col.startswith("item_")]
    return GEE_TERMS + item_terms


def build_gee_formula(outcome="SEEN", terms=None):
    terms = GEE_TERMS if terms is None else terms
    return f"{outcome} ~ " + " + ".join(terms)


def fit_gee_model(
    df,
    outcome="SEEN",
    formula=None,
    id_col="id",
):
    if formula is None:
        formula = build_gee_formula(outcome, get_available_terms(df))

    gee_model = smf.gee(
        formula=formula,
        groups=id_col,
        data=df,
        family=sm.families.Binomial(),
        cov_struct=Exchangeable(),
    )
    return gee_model.fit()


TERM_LABELS = {
    "Intercept": "Intercept",
    "gender_female": "Female",
    "education_less_bachelor": "< Bachelor",
    "education_great_bachelor": "> Bachelor",
    "platform_gemini": "Gemini",
    "platform_claude": "Claude",
    "usage_freq_weekly": "Weekly",
    "usage_freq_monthly": "Monthly",
    "usage_duration_less_12_months": "6-12 months",
    "usage_duration_less_6_months": "< 6 months",
    "age": "Age",
    "num_platforms_used": "Number of Platforms Used",
}

TERM_GROUPS = [
    ("Gender (vs. Male)", ["gender_female"]),
    ("Education (vs. Bachelor)", ["education_less_bachelor", "education_great_bachelor"]),
    ("Platform (vs. ChatGPT)", ["platform_gemini", "platform_claude"]),
    ("Usage Frequency (vs. Daily)", ["usage_freq_weekly", "usage_freq_monthly"]),
    (
        "Usage Duration (vs. > 12 months)",
        ["usage_duration_less_12_months", "usage_duration_less_6_months"],
    ),
]

TERM_TO_GROUP = {
    term: group_label
    for group_label, terms in TERM_GROUPS
    for term in terms
}


def format_p_value(p_value):
    if p_value < 0.001:
        return "< .001"
    return f"{p_value:.3f}".replace("0.", ".")


def format_item_label(term):
    if term.startswith("item_"):
        term = term[len("item_"):]
    return term.replace("_", " ").title()


def get_item_reference(gee_result):
    data = gee_result.model.data.frame
    if "item" not in data:
        return None
    item_terms = [term for term in gee_result.params.index if term.startswith("item_")]
    dummy_items = {term[len("item_"):] for term in item_terms}
    for item in pd.unique(data["item"]):
        if item not in dummy_items:
            return format_item_label(f"item_{item}")
    return None


def make_odds_ratio_table(gee_result):
    conf = gee_result.conf_int()
    params = gee_result.params
    rows = []
    added_groups = set()

    def add_term(term, label=None):
        beta = params[term]
        se = gee_result.bse[term]
        ci_lower = np.exp(conf.loc[term, 0])
        ci_upper = np.exp(conf.loc[term, 1])
        rows.append({
            "Parameter": label or TERM_LABELS.get(term, format_item_label(term)),
            "β": f"{beta:.3f}",
            "OR": f"{np.exp(beta):.3f}",
            "SE": f"{se:.3f}",
            "95% Wald CI (OR)": f"[{ci_lower:.3f}, {ci_upper:.3f}]",
            "Wald χ²": f"{(beta / se) ** 2:.3f}",
            "p": format_p_value(gee_result.pvalues[term]),
        })

    def add_group(label):
        rows.append({
            "Parameter": label,
            "β": "",
            "OR": "",
            "SE": "",
            "95% Wald CI (OR)": "",
            "Wald χ²": "",
            "p": "",
        })

    item_reference = get_item_reference(gee_result)
    item_group_label = "Item" if item_reference is None else f"Item (vs. {item_reference})"

    numeric_terms = ["age", "num_platforms_used"]
    table_terms = (
        ["Intercept"]
        + [term for term in numeric_terms if term in params.index]
        + [
            term
            for term in params.index
            if term not in {"Intercept", *numeric_terms}
        ]
    )

    for term in table_terms:
        group_label = TERM_TO_GROUP.get(term)
        if term.startswith("item_"):
            group_label = item_group_label

        if group_label and group_label not in added_groups:
            add_group(group_label)
            added_groups.add(group_label)

        add_term(term)

    return pd.DataFrame(rows)
