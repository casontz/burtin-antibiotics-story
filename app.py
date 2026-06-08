import streamlit as st
import pandas as pd
import altair as alt

st.set_page_config(
    page_title="Burtin Antibiotic Data Story",
    layout="wide"
)

st.title("The Story Behind Antibiotic Effectiveness")

st.write("""
This data story explores Burtin’s antibiotic dataset, which compares the minimum inhibitory
concentration, or MIC, of Penicillin, Streptomycin, and Neomycin against different bacterial
species. A lower MIC means the antibiotic is more effective because less of it is needed to stop
bacterial growth.
""")

st.write("""
The main story I chose is that **Gram staining helps explain antibiotic effectiveness**, especially
for Penicillin. The data shows that many Gram-positive bacteria need much lower amounts of
Penicillin, while Gram-negative bacteria often require higher concentrations.
""")

color_scale = alt.Scale(
    domain=["negative", "positive"],
    range=["#7FC8A9", "#0F4C81"]
)

df = pd.read_json("burtin.json")

df_long = df.melt(
    id_vars=["Bacteria", "Gram_Staining", "Genus"],
    value_vars=["Penicillin", "Streptomycin", "Neomycin"],
    var_name="Antibiotic",
    value_name="MIC"
)

st.header("Penicillin Shows the Clearest Pattern")

st.write("""
This chart focuses only on Penicillin because this antibiotic shows the strongest difference
between Gram-positive and Gram-negative bacteria. The bars are sorted by MIC so the most sensitive
bacteria appear at the top.
""")

penicillin = df_long[df_long["Antibiotic"] == "Penicillin"].copy()
penicillin = penicillin.sort_values("MIC", ascending=True)

bar_chart = alt.Chart(penicillin).mark_bar().encode(
    x=alt.X("MIC:Q", title="Minimum Inhibitory Concentration (MIC)"),
    y=alt.Y("Bacteria:N", sort=list(penicillin["Bacteria"]), title="Bacteria"),
    color=alt.Color(
    "Gram_Staining:N",
    title="Gram Staining",
    scale=alt.Scale(
        domain=["negative", "positive"],
        range=["#7FC8A9", "#0F4C81"]
    )
),
    tooltip=["Bacteria", "Gram_Staining", "MIC"]
).properties(
    height=500,
    title="Penicillin Effectiveness Across Bacterial Species"
)

st.altair_chart(bar_chart, use_container_width=True)

st.write("""
This chart shows that Penicillin is especially effective against several Gram-positive bacteria,
which appear with very low MIC values. In comparison, many Gram-negative bacteria have much higher
MIC values, meaning Penicillin is less effective against them.
""")

st.header("Comparing All Three Antibiotics")

st.write("""
The next chart compares MIC values for all three antibiotics. Each point represents one bacteria-antibiotic
combination. This makes it easier to see whether the Gram staining pattern appears across all antibiotics
or mostly stands out for Penicillin.
""")

scatter_chart = alt.Chart(df_long).mark_circle(size=110, opacity=0.8).encode(
    x=alt.X("Antibiotic:N", title="Antibiotic"),
    y=alt.Y("MIC:Q", title="Minimum Inhibitory Concentration (MIC)"),
    color=alt.Color(
    "Gram_Staining:N",
    title="Gram Staining",
    scale=alt.Scale(
        domain=["negative", "positive"],
        range=["#7FC8A9", "#0F4C81"]
    )
),
    tooltip=["Bacteria", "Gram_Staining", "Antibiotic", "MIC"]
).properties(
    height=450,
    title="MIC Distribution by Antibiotic"
)

st.altair_chart(scatter_chart, use_container_width=True)

st.write("""
The scatter plot shows that Streptomycin and Neomycin have a more mixed pattern than Penicillin.
They still vary by bacterial species, but the difference between Gram-positive and Gram-negative
bacteria is not as visually extreme.
""")

st.header("Average MIC by Antibiotic")

st.write("""
While the previous charts examined individual bacteria, this chart summarizes the
overall effectiveness of each antibiotic by comparing their average MIC values.
Lower average MIC values indicate that, on average, less antibiotic is needed to
inhibit bacterial growth.
""")

avg_mic = (
    df_long.groupby("Antibiotic")["MIC"]
    .mean()
    .reset_index()
)

order = ["Penicillin", "Streptomycin", "Neomycin"]

avg_chart = alt.Chart(avg_mic).mark_bar().encode(
    x=alt.X(
        "Antibiotic:N",
        sort=order,
        title="Antibiotic"
    ),
    y=alt.Y(
        "MIC:Q",
        title="Average MIC"
    ),
    color=alt.value("#0F4C81"),
    tooltip=[
        alt.Tooltip("Antibiotic:N"),
        alt.Tooltip("MIC:Q", format=".2f")
    ]
).properties(
    height=400,
    title="Average MIC Across the Three Antibiotics"
)

st.altair_chart(avg_chart, use_container_width=True)

st.write("""
At first glance, this chart suggests that some antibiotics are generally more effective
than others. However, averages can hide important differences between bacterial species.
For example, Penicillin appears highly effective overall, but the earlier charts showed
that its effectiveness depends strongly on whether the bacteria are Gram-positive or
Gram-negative. This highlights the importance of looking beyond summary statistics and
examining the underlying patterns within the data.
""")
st.write("""
Even though averages simplify the data, they help reinforce that antibiotic effectiveness is not the
same across all treatments. The more detailed charts show why it is important to look at individual
bacteria and Gram staining instead of only relying on an overall average.
""")