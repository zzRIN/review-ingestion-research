import requests  # Import the HTTP request library.
import json  # Import JSON serialization utilities.

# Define the API configuration.
API_URL = "https://api.steampowered.com/IUserReviewsService/GetAppReviews/v1/"
APP_ID = 413150  # Identify Stardew Valley.
PAGE_SIZE = 5  # Limit the proposed sample size.

# Define the review query parameters.
query = {
    "appid": APP_ID,  # Select the target game.
    "filter": 1,  # Sort by recent creation time.
    "languages": ["english"],  # Select English reviews.
    "cursor": "*",  # Start from the first page.
    "num_per_page": PAGE_SIZE,  # Set the page size.
    "review_type": 0,  # Include positive and negative reviews.
    "purchase_type": 1  # Include all purchase types.
}

# Convert the Python dictionary into a JSON string.
params = {
    "input_json": json.dumps(query)
}

# Inspect the original and serialized data.
print("Original data type:", type(query))
print("Serialized data type:", type(params["input_json"]))
print("Request parameters:", params)

# Create an HTTP GET request object.
request = requests.Request(
    method="GET",  # Specify the HTTP method.
    url=API_URL,  # Specify the API endpoint.
    params=params  # Attach the serialized parameters.
)

# Prepare the request without sending it.
prepared_request = request.prepare()

# Inspect the final request.
print("\n--- Prepared Request ---")
print("HTTP Method:", prepared_request.method)
print("Request URL:", prepared_request.url)

# Define a fictional API response for offline testing.
mock_response = """
{
    "reviews": [
        {
            "recommendationid": "1001",
            "review": "Great gameplay and beautiful graphics.",
            "voted_up": true,
            "timestamp_created": 1700000000,
            "timestamp_updated": 1700000000,
            "language": "english"
        },
        {
            "recommendationid": "1002",
            "review": "The game crashes frequently.",
            "voted_up": false,
            "timestamp_created": 1700003600,
            "timestamp_updated": 1700007200,
            "language": "english"
        }
    ],
    "cursor": "MOCK_CURSOR_2"
}
"""

# Deserialize the JSON string into a Python dictionary.
response_data = json.loads(mock_response)

# Extract the list of review records.
reviews = response_data["reviews"]

# Extract the cursor for the next page.
next_cursor = response_data.get("cursor")

# Inspect the parsed response.
print("\n--- Mock Response Parsing ---")
print("Response type:", type(response_data))
print("Reviews type:", type(reviews))
print("Number of reviews:", len(reviews))
print("Next cursor:", next_cursor)

# Extract individual fields from each review.
print("\n--- Review Field Extraction ---")

for review in reviews:  # Iterate through the review records.
    review_id = review.get("recommendationid")
    review_text = review.get("review")
    recommendation = review.get("voted_up")
    created_at = review.get("timestamp_created")
    updated_at = review.get("timestamp_updated")
    language = review.get("language")

    # Display the fictional review fields.
    print("\nReview ID:", review_id)
    print("Review text:", review_text)
    print("Recommended:", recommendation)
    print("Created timestamp:", created_at)
    print("Updated timestamp:", updated_at)
    print("Language:", language)

from datetime import datetime, timezone  # Import datetime utilities.

# Convert Unix timestamps into UTC datetime objects.
print("\n--- Timestamp Conversion ---")

for review in reviews:  # Process each fictional review.
    created_timestamp = review.get("timestamp_created")
    updated_timestamp = review.get("timestamp_updated")

    # Convert the creation timestamp to UTC.
    created_datetime = datetime.fromtimestamp(
        created_timestamp,
        tz=timezone.utc
    )

    # Convert the update timestamp to UTC.
    updated_datetime = datetime.fromtimestamp(
        updated_timestamp,
        tz=timezone.utc
    )

    # Display the converted timestamps.
    print("\nReview ID:", review.get("recommendationid"))
    print("Created at:", created_datetime)
    print("Updated at:", updated_datetime)

    # Check whether the review has been modified.
    print("Review modified:", updated_datetime > created_datetime)
