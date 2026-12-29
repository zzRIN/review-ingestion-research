# Steam User Reviews API Research

## Research Objective

Evaluate Steam as a potential live customer feedback
source for sentiment analysis and product improvement.

## Source Overview

Steam provides customer reviews for games and digital
software. Its cross-industry applicability is limited.

## API Endpoint

GET https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/

The legacy reviews endpoint has been deprecated.
The proposed evaluation uses the documented replacement.

## Proposed Test Configuration

- Product: Stardew Valley
- App ID: 413150
- HTTP method: GET
- Parameter encoding: input_json
- Language: English
- Sort order: Recent
- Sample size: 5 reviews per page
- Pagination: Cursor-based

## Expected Fields

| Field | Analytical Purpose |
|---|---|
| recommendationid | Review identification |
| review | Text analysis |
| voted_up | Binary recommendation |
| timestamp_created | Creation-time tracking |
| timestamp_updated | Modification tracking |
| language | Language validation |

## Collection Considerations

- Anonymous access is documented.
- Response caching may affect repeatability tests.
- Actual rate-limit behavior remains untested.
- Binary recommendations differ from numerical ratings.

## Data Usage and Privacy

Commercial usage permissions remain unconfirmed.
Applicable access conditions must be clarified before
automated retrieval.

Raw reviews, personal information, and credentials
will not be published.

## Evidence Status

- Official documentation: Reviewed.
- Live API retrieval: Not tested.
- Pagination: Not tested.
- Data quality: Not tested.
- Long-term reliability: Not verified.

## References

- https://partner.steamgames.com/doc/webapi/IUserReviewsService
- https://partner.steamgames.com/doc/store/getreviews
- https://steamcommunity.com/dev/apiterms
- https://store.steampowered.com/subscriber_agreement/