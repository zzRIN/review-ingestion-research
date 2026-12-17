
# Mozilla Add-ons API — Preliminary Source Research

## Objective

Evaluate the feasibility of retrieving newly available customer
feedback from Mozilla Add-ons (AMO) for downstream sentiment
analysis and product feedback analytics.

## Source Overview

Mozilla Add-ons provides ratings and user feedback for browser
extensions and other digital products.

The platform is a potential source of structured software-related
customer feedback, although its commercial coverage is primarily
limited to digital products.

## API Endpoint

GET https://addons.mozilla.org/api/v5/ratings/rating/

## Initial Test Configuration

- Add-on: ublock-origin
- HTTP method: GET
- Page size: 5
- Authentication: Not specified for ordinary public rating retrieval
- Request scope: Limited, read-only feasibility testing

## Expected Fields

| Field | Description |
|---|---|
| id | Rating identifier |
| body | Review text, potentially null |
| score | Numerical rating |
| created | Creation timestamp, to be verified |
| modified | Modification timestamp, to be verified |
| addon | Associated product metadata |
| version | Product version metadata |

## Collection Considerations

The API supports pagination. Ratings without review text may
be included in the response.

When querying by add-on without a version filter, the results
represent each user's latest rating for that add-on rather than
necessarily providing a complete historical event log.

Repeated collection and incremental ingestion feasibility remain
subject to practical verification.

## Access, Privacy, and Usage Restrictions

Public API availability does not establish unrestricted commercial
usage or redistribution rights.

Commercial usage permissions and numerical rate limits remain
unconfirmed.

Practical tests must respect applicable platform policies.
Only non-sensitive aggregate findings will be retained for
research documentation. Reviewer identities, raw responses,
review datasets, and credentials will not be published.

## Evidence Status

- Official API documentation: Reviewed
- Live API accessibility: Practically verified
- Individual review text: Practically verified
- Review ID and rating availability: Practically verified
- Creation timestamps: Practically verified
- Two-page pagination: Practically verified
- Short-term repeated retrieval: Practically verified
- Server-side text filtering: Practically verified
- Modification timestamp availability: No parseable values observed
- Long-term incremental collection: Not verified
- Numerical rate limits: Unconfirmed
- Commercial usage permission: Unconfirmed

## Preliminary Assessment

Mozilla AMO is a promising technical candidate for software
feedback analysis, subject to practical verification and
applicable data usage permissions.

## References

- https://mozilla.github.io/addons-server/topics/api/ratings.html
- https://mozilla.github.io/addons-server/topics/api/overview.html
- https://www.mozilla.org/en-US/about/legal/amo-policies/
- https://www.mozilla.org/en-US/about/legal/terms/mozilla/
- https://www.mozilla.org/en-US/about/legal/acceptable-use/
