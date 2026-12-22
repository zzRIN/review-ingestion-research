
# Mozilla Add-ons API — Feasibility Evaluation

## 1. Executive Summary

Mozilla Add-ons (AMO) was evaluated as a potential live
customer feedback source for sentiment analysis and
product feedback analytics.

Practical testing confirmed API accessibility, structured
review metadata, pagination, short-term repeated retrieval,
and effective server-side text filtering within the
inspected samples.

Mozilla is a promising technical candidate for software-related
feedback analytics. However, its industry coverage, modification
tracking capabilities, long-term collection reliability, and
commercial usage permissions require further consideration.

**Recommendation:** Retain Mozilla for comparative evaluation
against additional live feedback sources.

## 2. Research Objective

Evaluate the feasibility of collecting newly available
customer feedback through the Mozilla Add-ons Ratings API.

The evaluation focuses on five dimensions:

- Accessibility of individual customer review text
- Availability and quality of review metadata
- Potential for repeated and incremental collection
- Downstream analytical value and commercial applicability
- Access restrictions and data usage permissions

## 3. Experimental Methodology

| Configuration | Value |
|---|---|
| Platform | Mozilla Add-ons (AMO) |
| Target product | uBlock Origin |
| API version | v5 |
| HTTP method | GET |
| Response format | JSON |
| Authentication | No explicit API credentials supplied |
| Page size | 5 |
| Initial test date | December 17, 2026 (UTC) |
| Unfiltered quality assessment sample | 10 records |
| Filtered quality assessment sample | 5 records |
| Pagination method | Page-based pagination |
| Programming language | Python |
| HTTP client | Requests |

### API Endpoint

    https://addons.mozilla.org/api/v5/ratings/rating/

### Test Design

1. Verify API accessibility and inspect the response schema.
2. Retrieve two consecutive pages of rating records.
3. Repeat the first-page request to assess short-term consistency.
4. Validate identifiers, ratings, text availability, and timestamps.
5. Evaluate server-side text filtering using `without_empty_body`.

Only minimized metadata and aggregate statistics were used
for the evaluation. No raw review dataset was saved or published.

## 4. Practical Test Results

### 4.1 API Accessibility

The initial API request returned HTTP 200 with a JSON
response without explicitly supplied API credentials.

| Metric | Observed Result |
|---|---|
| HTTP status | 200 OK |
| Content-Type | application/json |
| API reported rating count | 22,389 |
| Initial records retrieved | 5 |
| Initial records containing text | 2 |
| Initial text completeness | 40% |
| Next-page URL | Available |
| JSON parsing | Successful |

The reported count represents matching rating records,
not the number of records actually retrieved.

### 4.2 Data Quality Assessment

Two consecutive pages were retrieved and combined into
a ten-record sample.

| Quality Metric | Observed Result |
|---|---:|
| Total records evaluated | 10 |
| Valid review identifiers | 10 |
| Missing or invalid identifiers | 0 |
| Duplicate identifiers | 0 |
| Non-empty review texts | 3 |
| Missing or empty texts | 7 |
| Text completeness | 30% |
| Valid numerical ratings | 10 |
| Invalid ratings | 0 |
| Valid rating rate | 100% |
| Parseable creation timestamps | 10 |
| Parseable modification timestamps | 0 |
| Creation timestamps with timezone | 10 |

All sampled identifiers, ratings, and creation timestamps
passed the implemented validation checks.

No parseable modification timestamps were observed,
indicating a potential limitation for update tracking.

### 4.3 Pagination Test

| Metric | Observed Result |
|---|---:|
| First-page records | 5 |
| Second-page records | 5 |
| Cross-page identifier overlap | 0 |
| Combined records | 10 |

Both pages were retrieved successfully without overlapping
review identifiers in the inspected sample.

This confirms basic pagination functionality but does not
guarantee duplicate-free or complete retrieval across
larger or changing datasets.

### 4.4 Repeat Retrieval Test

| Metric | Observed Result |
|---|---:|
| Original unique identifiers | 5 |
| Repeated unique identifiers | 5 |
| Matching identifiers | 5 |
| Newly observed identifiers | 0 |
| No longer observed identifiers | 0 |

The repeated first-page request returned the same set
of five review identifiers.

This confirms short-term retrieval consistency at the
identifier level. It does not establish long-term
incremental ingestion reliability or content consistency.

### 4.5 Server-Side Text Filtering

An additional experiment was conducted using the
following query parameter:

    filter=without_empty_body

| Metric | Unfiltered | Filtered |
|---|---:|---:|
| API reported record count | 22,389 | 5,934 |
| Records evaluated | 10 | 5 |
| Non-empty review texts | 3 | 5 |
| Missing or empty texts | 7 | 0 |
| Text completeness | 30% | 100% |
| Valid review identifiers | 100% | 100% |
| Valid numerical ratings | 100% | 100% |
| Parseable creation timestamps | 100% | 100% |
| Parseable modification timestamps | 0% | 0% |

All five records retrieved using the filter contained
non-empty review text.

The filtered API count represents approximately 26.5%
of the previously reported unfiltered count.

This suggests that server-side filtering can substantially
reduce unnecessary record retrieval for text-based
analytics.

The count comparison is approximate because the queries
were executed at different times. Actual network bandwidth
and processing performance were not measured.

## 5. Schema Assessment

| Normalized Field | Mozilla Field | Assessment |
|---|---|---|
| review_id | id | Available and validated |
| review_text | body | Available; may be empty |
| rating | score | Available and validated |
| created_at | created | Available and parseable |
| updated_at | modified | No parseable values observed |
| product_metadata | addon | Field observed |
| product_version | version | Field observed |

The available fields provide a useful foundation for
a normalized customer feedback schema.

The absence of usable modification timestamps may
require alternative update detection strategies,
such as periodic reconciliation or content comparison,
in a future authorized ingestion system.

## 6. Analytical and Commercial Applicability

Mozilla Add-ons offers potential analytical value for:

- Customer sentiment analysis
- Software usability evaluation
- Recurring issue and complaint identification
- Feature request analysis
- Product improvement analytics
- Rating-based satisfaction analysis

Server-side text filtering is particularly useful for
NLP-oriented applications because it allows retrieval
to focus on records containing textual feedback.

However, the platform primarily covers browser extensions
and digital products. Its applicability to physical
products and other service industries is limited.

Text presence alone does not guarantee semantic quality,
and the retrieved text has not been evaluated for language,
relevance, spam, or sentiment classification performance.

## 7. Risks and Limitations

| Risk | Potential Impact |
|---|---|
| Unconfirmed commercial usage rights | May restrict intended deployment |
| Limited industry coverage | Reduces cross-industry applicability |
| Missing usable modification timestamps | Complicates update detection |
| Latest-rating behavior | May limit historical feedback coverage |
| Unverified numerical rate limits | Creates uncertainty for collection planning |
| Changing paginated results | May introduce duplicates or omissions |
| Small experimental sample | Limits statistical generalization |
| Unverified long-term collection reliability | Prevents production-readiness conclusions |

Public API accessibility does not establish permission
for unrestricted commercial use, redistribution,
or model training.

Production-scale collection should not proceed until
applicable usage permissions have been clarified.

## 8. Evidence Classification

### Practically Verified

- Successful HTTP access and JSON parsing
- Individual rating record accessibility
- Review text availability
- Review identifier and rating validity within the sample
- Creation timestamp availability and timezone information
- Two-page pagination
- Short-term repeated retrieval
- Server-side text filtering
- 100% text completeness in the five-record filtered sample

### Documentation-Based Findings

- Official ratings API endpoint
- Supported pagination parameters
- Supported text filtering parameter
- Latest-rating behavior for applicable add-on queries

### Unresolved Questions

- Commercial usage permissions
- Model training permissions
- Numerical API rate limits
- Long-term incremental collection reliability
- Reliable detection of modified reviews
- Platform-wide text availability and quality
- Broader commercial applicability

## 9. Preliminary Recommendation

Mozilla Add-ons should be retained as a technically
promising candidate for live software-related customer
feedback analytics.

The experiments demonstrate accessible structured data,
usable review metadata, pagination, short-term retrieval
consistency, and effective text filtering within the
inspected samples.

For text-based analytics, the `without_empty_body`
parameter is recommended where applicable.

Nevertheless, Mozilla should not yet be selected as the
primary production data source due to unresolved usage
permissions, limited industry coverage, and unverified
long-term ingestion reliability.

The next step is to compare Mozilla with additional
live feedback platforms using consistent evaluation
criteria before making a final source recommendation.

## 10. Reproducibility

The experiment implementation is available at:

    experiments/mozilla_reviews.py

Run the basic API and text-filtering tests:

    python experiments/mozilla_reviews.py

Run the extended pagination and repeated retrieval tests:

    python experiments/mozilla_reviews.py --extended

Practical tests should only be performed where permitted
under applicable platform policies.

Live API counts and sampled records may change over time.

## 11. References

- Mozilla Ratings API:
  https://mozilla.github.io/addons-server/topics/api/ratings.html

- Mozilla API Overview:
  https://mozilla.github.io/addons-server/topics/api/overview.html

- Mozilla Add-ons Policies:
  https://www.mozilla.org/en-US/about/legal/amo-policies/

- Mozilla Website Terms of Use:
  https://www.mozilla.org/en-US/about/legal/terms/mozilla/

- Mozilla Acceptable Use Policy:
  https://www.mozilla.org/en-US/about/legal/acceptable-use/
