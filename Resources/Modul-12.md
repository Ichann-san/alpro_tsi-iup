# Week 15 · Module 12 · Exploratory Data Analysis

**Algorithms and Programming | TSI International Undergraduate Program**

**Study format**

Read the worked tables, then try the interpretation questions with a calculator or by hand.

**Prerequisites**

Percentages, averages, and basic familiarity with rows and columns.

## 1. What EDA helps you find

Exploratory data analysis, or **EDA**, is the process of looking through data to understand what was recorded, spot quality problems, and describe patterns worth investigating. You move between tables, summaries, and charts as new questions come up. An unexpected chart can send you back to the original records. [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/eda/section1/eda11.htm)

After this module, you should be able to:

- define what a row represents and identify each variable's type and unit;
- choose and justify a policy for missing, repeated, and invalid values;
- calculate and interpret summaries, including a pooled defect rate;
- select a chart for a question about distributions, comparisons, or relationships;
- report an observation with its denominator, evidence, and limitations.

| Activity | Main question | Production example |
| --- | --- | --- |
| Exploration | What patterns or quality issues appear in these records? | Do some batches take unusually long? |
| Hypothesis testing | Is the evidence consistent with a specified claim under a stated analysis plan? | Is an observed difference between lines larger than we would expect from chance under a particular model? |
| Prediction | How well can past data estimate an unknown outcome? | How accurately can we forecast the duration of a future batch? |

EDA can suggest a hypothesis. A follow-up analysis can test it using an appropriate design and assumptions. Holding out new data for that follow-up helps avoid treating a pattern found by exploration as independent confirmation.

<!-- TODO(media): Show how the analyst moves between the raw table, an inspection checklist, summaries, and a follow-up question. -->

## 2. Start with the source and the unit of observation

The worked example uses a **synthetic training log**. The intended unit of observation is one completed production batch. The table covers three dates. In a real study, record who exported the log, which dates or lines it covers, whether any batches were excluded, and how measurements and defect counts were collected. A **population** is the set you want to learn about. A **sample** is the portion observed. A short log can describe the recorded batches, while drawing conclusions about the factory requires evidence that the log covers the relevant conditions.

Here are the raw rows. A dash marks an unrecorded value.

| Batch ID | Date | Line | Shift | Units produced | Defective units | Duration (min) |
| --- | --- | --- | --- | ---: | ---: | ---: |
| B01 | Dec 1 | A | Day | 100 | 2 | 22 |
| B02 | Dec 1 | A | Day | 200 | 8 | 24 |
| B03 | Dec 1 | A | Night | 50 | 3 | 26 |
| B04 | Dec 2 | B | Day | 100 | 3 | 28 |
| B05 | Dec 2 | b | Night | 50 | 2 | 30 |
| B06 | Dec 2 | B | Night | 100 | 8 | 50 |
| B07 | Dec 3 | B | Day | 100 | 4 | - |
| B08 | Dec 3 | A | Day | 80 | 83 | 27 |
| B02 | Dec 1 | A | Day | 200 | 8 | 24 |

There are nine rows and seven columns. Batch ID is a **candidate key**, a column expected to identify each observation uniquely. Confirm that the data source really uses it that way before removing a repeated ID. In an event log, one batch could legitimately have several rows.

### Read column types by their meaning

| Type | Example | Appropriate first operation |
| --- | --- | --- |
| Identifier | Batch ID | Check uniqueness and use it to locate records |
| Nominal category | Line or shift | Count or compare groups |
| Ordinal category | Inspection grade such as low, medium, high | Compare ordered levels |
| Discrete number | Units produced or defective units | Count, sum, or find proportions |
| Continuous measurement | Duration in minutes, even if rounded to whole minutes | Examine its distribution and spread |
| Temporal value | Production date | Order observations and check the time window |

A line code stored as a number still represents a category. A date stored as text still needs calendar order. Ask what a value means before deciding how to summarize it.

## 3. Inspect the raw table

Start with table shape, column names, units, data types, and representative rows. Then look for missing values, unexpected categories, repeated keys, and values that violate the process rules. For a defect rate, the relevant rules are whole counts, positive production, and defective units between zero and produced units. A zero count is a real measurement. A missing count tells you the measurement is unknown.

### Record each quality decision

| Finding | Policy for this example | Reason |
| --- | --- | --- |
| B02 repeats with the same fields | Keep one row after confirming both came from the same export event | Counting both would give one batch extra weight |
| Line value `b` occurs once | Standardize it to `B` after confirming the line code list | Letter case would otherwise split one line into two groups |
| B07 is missing duration | Keep B07 for count and defect summaries. Exclude its missing duration from duration summaries | Its production and defect measurements are present |
| B08 has 83 defective units out of 80 produced | Flag the row for correction and exclude it from this worked analysis | The counts violate the process rule |

The analysis keeps seven batches for defect summaries and six for duration summaries. Record those two denominators alongside the results. Preserve the raw table and record which rows were changed or excluded.

For missing values, consider whether the absence is related to the outcome. If longer batches are more likely to lack a recorded finish time, the observed durations may be systematically low. Replacing a missing time with the median would reduce the apparent spread and would require an explicit justification. Recovering the measurement from a source log may be preferable if that record exists.

## 4. Summarize one variable at a time

**Univariate exploration** looks at one variable. Start with counts and proportions for categories. For example, four of seven retained batches are from line B, about 57%. Always name the denominator. That percentage describes batches. A proportion based on total units produced answers a different question.

For durations, the six observed values in ascending order are `22, 24, 26, 28, 30, 50` minutes.

| Statistic | Worked result | What it describes |
| --- | --- | --- |
| Count | 6 observed values | Number included |
| Minimum and maximum | 22 and 50 min | Observed endpoints |
| Range | 50 - 22 = 28 min | Distance between endpoints |
| Mean | 180 / 6 = 30 min | Total duration divided by the observed count |
| Median | (26 + 28) / 2 = 27 min | Middle location |
| First and third quartiles | 24 and 30 min | Middle positions of the lower and upper halves |
| Interquartile range (IQR) | 30 - 24 = 6 min | Spread between those quartiles |
| Sample variance | 520 / (6 - 1) = 104 min² | Squared spread around the mean |
| Sample standard deviation | √104 ≈ 10.2 min | Spread around the mean in the original unit |

A **quantile** marks a position in ordered data. Quartiles correspond to the 25%, 50%, and 75% positions under a chosen calculation rule. This example takes the median of each half for the first and third quartiles. Other quantile methods can yield different values on small datasets, so record the convention when it matters.

To obtain the sum of squared deviations for the variance, subtract 30 from every duration, square each difference, and add the squares. This gives `64 + 36 + 16 + 4 + 0 + 400 = 520`. Sample variance uses `n - 1` when estimating variance from a sample. A population variance describing the entire set of interest uses `n`.

### Describe shape and investigate unusual values

Most observations are between 22 and 30 minutes, with one more distant value at 50. This gives the observed values a longer right tail and pulls the mean above the median. With six measurements, describe this as a pattern in these records.

One common **outlier screening** rule flags observations below `Q1 - 1.5 × IQR` or above `Q3 + 1.5 × IQR`. With the quartile convention above, the upper fence is `30 + 1.5 × 6 = 39` minutes. B06 exceeds it. The flag prompts a source check. If its 50 minutes reflect a documented stoppage, retain it for a summary of actual production and explain the event. If you report routine runs separately, describe that selection and show how the result changes.

<!-- TODO(media): Mark the six durations on a number line and show how the mean and upper fence respond to the 50-minute batch. -->

## 5. Compare groups using the right denominator

**Bivariate exploration** compares two variables. Here, line is categorical and defect rate is numerical. The rate for a line is its total defective units divided by its total produced units.

| Line | Included batches | Produced | Defective | Defective units / produced units |
| --- | ---: | ---: | ---: | ---: |
| A | 3 | 350 | 13 | 3.71% |
| B | 4 | 350 | 17 | 4.86% |
| All | 7 | 700 | 30 | 4.29% |

The pooled rate is `30 / 700 ≈ 4.29%`. Each produced unit contributes equally. The unweighted mean of the seven batch rates is `(2% + 4% + 6% + 3% + 4% + 8% + 4%) / 7 ≈ 4.43%`. That summary gives equal weight to each batch. Use the pooled rate to estimate the fraction of produced units recorded as defective and the batch-rate mean to describe the average of the observed batch percentages.

A pooled chart can also hide differences in group composition. Show group counts alongside group rates. If product mix or inspection procedures differ by line, compare like groups before interpreting a line difference.

## 6. Explore relationships and time patterns

A scatter plot can compare two numbers, such as produced units and duration. Each dot represents a batch with both measurements. When inspecting a scatter plot, note direction, spread, clusters, gaps, and isolated points. B02 and B06 illustrate why a single pattern may be misleading. B02 produced 200 units in 24 minutes, while B06 produced 100 in 50 minutes. The recorded durations alone cannot establish whether batch size, a stoppage, or another condition accounts for the gap.

**Correlation** summarizes the strength and direction of an association. Pearson's correlation measures linear association. A value near zero can occur even when a nonlinear relationship exists, so inspect the plot. A single distant observation can also affect the coefficient. A **confounder** is a factor associated with both the comparison and the outcome that may account for part of the observed association. Product type could confound a line comparison if lines handle different products and those products have different defect risks.

**Multivariate exploration** adds context from more than two variables. For example, compare the association between size and duration across lines and inspect whether the day or night shift changes the pattern. Small subgroups can be unstable. Report their sample sizes and phrase results as observations about these batches.

For ordered time data, mark gaps and distinguish counts from rates. In this table, all line A batches in the analysis occur on Dec 1, while line B contributes Dec 2 and Dec 3. Line and date are entangled. Comparing these seven records cannot separate a line effect from a date effect.

## 7. Choose charts by the question

| Question | Starting chart | What to check |
| --- | --- | --- |
| How many batches fall into each category? | Bar chart | Give the categories and counts. Start the count axis at zero. |
| How are measured durations distributed? | Histogram, or a dot plot for this small sample | Include units. Histogram bin width changes the visible pattern. |
| Do duration distributions differ by line? | Side-by-side dot plots or box plots | Use the same scale and show group sample sizes. |
| Do size and duration vary together? | Scatter plot | Label both units and identify missing pairs and unusual points. |
| How does defect rate change over time? | Line chart of date-level rates | Use chronological order and state the units produced per date. |

A **histogram** groups numeric observations into intervals. A **bar chart** displays counts or values for separate categories. A **box plot** summarizes median and quartiles, with whiskers defined by a stated rule. For small samples, display the individual observations whenever possible so the viewer can see how much evidence supports the summary.

Give each chart a clear question, a title or caption, labels with units, and an interpretable scale. Use symbols or direct labels when color distinguishes groups.

<!-- TODO(media): Compare a duration dot plot, a line-level defect-rate chart, and a scatter plot of duration against batch size. -->

## 8. Where the Python libraries fit

| Library | Main data model | Role in the workflow |
| --- | --- | --- |
| pandas | `DataFrame`, a labeled table, and `Series`, a labeled one-dimensional object | Read tables, filter records, check quality, and summarize by group |
| NumPy | `ndarray`, an array with a single data type and one or more dimensions | Compute numerical summaries and apply operations to arrays |
| Matplotlib | A Figure containing one or more Axes | Draw values and add labels, scales, legends, and annotations |

For a two-dimensional numerical array of batches by measurement, reducing NumPy axis 0 combines rows and gives one result per column. Reducing axis 1 combines columns and gives one result per row. Combining values is meaningful only when the measurements and units support that operation.

A pandas table keeps column names and can store a mix of identifiers, categories, and numerical variables. A NumPy array is useful when selected columns share a suitable numerical representation. Matplotlib can display the resulting observations or summaries. [pandas table model](https://pandas.pydata.org/docs/getting_started/intro_tutorials/01_table_oriented.html) · [NumPy beginner guide](https://numpy.org/doc/stable/user/absolute_beginners.html) · [Matplotlib Quick Start](https://matplotlib.org/stable/users/explain/quick_start.html)

## 9. Report what the data supports

An EDA report should give the source, time window, unit of observation, cleaning decisions, denominators, findings, and limitations. State which questions need more data or a different study design.

A short report for the worked log might read:

> The three-day training log yielded seven retained batches after one confirmed duplicate and one invalid record were excluded. Line B recorded 17 defective units out of 350 (4.86%) and line A recorded 13 out of 350 (3.71%). Line and date were entangled in the retained records. The six observed batch durations had a median of 27 minutes, with the 50-minute B06 batch flagged for review. Recover the missing B07 duration and collect records for both lines on the same dates and under comparable production conditions.

## 10. Study questions

1. What does one row represent? Which condition could make a repeated batch ID legitimate?
2. Why can B07 contribute to the pooled defect rate? Which calculation excludes it?
3. Recalculate the pooled rate if B07 is omitted from every summary. Explain what changed.
4. Recalculate the mean and median duration without B06. What does this show about the two summaries?
5. Choose a chart for comparing durations by line. How would you show the small number of observations?
6. A supervisor attributes line B's higher observed rate to the machine. Write one evidence-based observation and one follow-up question.
7. How would you document your chart and cleaning choices so another student could reproduce the same findings?

**Previous resource**

[Practicum 6 - Sorting, Searching, and Big O](Practicum-6.md)
