
# Live Customer Feedback Ingestion Research

## Overview

This repository explores the feasibility of collecting newly available
customer feedback from live data sources through public APIs and
other permitted programmatic access methods.

The research focuses on data accessibility, collection reliability,
structured review fields, and downstream analytical value.

## Research Objectives

- Identify viable live customer feedback sources.
- Evaluate access to individual review text and metadata.
- Assess the feasibility of repeated and incremental collection.
- Conduct small-scale practical tests where permitted.
- Document technical findings and data usage limitations.
- Recommend a suitable data source for future implementation.

## Evaluation Criteria

| Criterion | Description |
|---|---|
| Accessibility | Availability of permitted programmatic access |
| Review Content | Access to individual customer review text |
| Metadata | Ratings, timestamps, and unique review identifiers |
| Continuity | Support for repeated and incremental collection |
| Analytical Value | Relevance to sentiment and customer feedback analysis |
| Usage Restrictions | Applicable licensing and platform policies |

## Methodology

1. Review official documentation and platform policies.
2. Identify candidate data sources.
3. Conduct limited API or endpoint tests where permitted.
4. Inspect response structures and field availability.
5. Evaluate data quality and collection feasibility.
6. Compare findings and document recommendations.

Documentation-based findings are distinguished from
practically verified results throughout the research.

## Technology Stack

- Python 3.11
- Requests
- Beautiful Soup
- JSON
- Git and GitHub
- Jupyter Notebook
- Visual Studio Code

## Current Status

- [x] Local Python development environment
- [x] Git and GitHub repository initialization
- [x] REST API and JSON parsing exercises
- [x] Mock API authentication exercises
- [x] Initial Mozilla Add-ons API evaluation
- [x] Mozilla pagination and repeatability tests
- [x] Mozilla data quality and text filtering tests
- [ ] Steam API evaluation
- [ ] Third live data source evaluation
- [ ] Cross-source comparative assessment
- [ ] Final source recommendation

## Research Findings

### Mozilla Add-ons

- [API Research](research/mozilla_api.md)
- [Practical Test Results](reports/mozilla_findings.md)
- [Experiment Code](experiments/mozilla_reviews.py)

### REST API Fundamentals

- [Practice Exercises](practice/rest_api/README.md)

## Preliminary Findings

Mozilla Add-ons has demonstrated initial technical
feasibility for collecting structured customer feedback.

Commercial usage permissions and long-term ingestion
reliability remain unconfirmed.

## Data Usage and Privacy

This repository contains research documentation, source code,
and non-sensitive test summaries only.

Raw review datasets, personal information, credentials,
and confidential materials are excluded from version control.

Public accessibility does not necessarily imply permission
for unrestricted collection, redistribution, or commercial use.

## Author

Erin
