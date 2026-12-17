
import argparse  # Import command-line argument parsing tools.
import requests  # Import the HTTP request library.
from datetime import datetime, timezone  # Import timestamp processing tools.
from urllib.parse import urlparse  # Import URL validation tools.
import time  # Import time-related functions.


# API configuration

API_URL = "https://addons.mozilla.org/api/v5/ratings/rating/"  # Define the official API endpoint.

ADDON_SLUG = "ublock-origin"  # Select the add-on for the initial test.

PAGE_SIZE = 5  # Limit the number of ratings per request.

PARAMS = {  # Define the initial query parameters.
    "addon": ADDON_SLUG,  # Specify the target add-on.
    "page": 1,  # Start from the first page.
    "page_size": PAGE_SIZE  # Request at most five ratings.
}  # Finish the query parameter dictionary.

HEADERS = {  # Define the request headers.
    "Accept": "application/json",  # Request JSON data.
    "Content-Type": "application/json",  # Follow the API documentation.
    "User-Agent": "ReviewIngestionResearch/0.1"  # Identify the research client.
}  # Finish the headers dictionary.


# Define a reusable API request function.

def fetch_page(url, params=None):  # Retrieve and inspect one page of ratings.

    parsed_url = urlparse(url)  # Parse the requested URL.

    if (parsed_url.scheme, parsed_url.netloc, parsed_url.path) != (
        "https",
        "addons.mozilla.org",
        "/api/v5/ratings/rating/"
    ):  # Restrict requests to the intended official endpoint.
        raise ValueError("Unexpected API URL")

    try:  # Attempt a network request.

        response = requests.get(  # Send an HTTP GET request.
            url,  # Specify the endpoint.
            params=params,  # Include query parameters when provided.
            headers=HEADERS,  # Include the request headers.
            timeout=(5, 15),  # Set connection and read timeouts.
            allow_redirects=False  # Do not follow unexpected redirects.
        )

        print("Request URL:", response.url)  # Display the requested endpoint.

        print("Status code:", response.status_code)  # Display the HTTP status.

        print("Content-Type:", response.headers.get("Content-Type"))  # Inspect the response format.

        if response.status_code == 429:  # Check whether the rate limit was reached.
            print("Retry-After:", response.headers.get("Retry-After"))

        response.raise_for_status()  # Raise an exception for HTTP errors.

        if response.status_code != 200:  # Require a successful response.
            raise ValueError("Unexpected HTTP status")

        data = response.json()  # Parse the JSON response.

    except requests.exceptions.RequestException as error:  # Handle request failures.

        raise SystemExit(f"Request failed: {type(error).__name__}") from None

    if not isinstance(data, dict):  # Validate the top-level response type.

        raise ValueError("Expected a JSON object")

    raw_reviews = data.get("results")  # Extract the returned ratings.

    if not isinstance(raw_reviews, list):  # Validate the ratings collection.

        raise ValueError("Expected a results list")

    if any(not isinstance(review, dict) for review in raw_reviews):  # Validate individual records.

        raise ValueError("Expected review objects")

    print("Top-level keys:", sorted(data.keys()))  # Inspect the response structure.

    print("API reported count:", data.get("count"))  # Display the total matching count.

    print("Records received:", len(raw_reviews))  # Display the current page size.

    print("Next page available:", bool(data.get("next")))  # Inspect pagination availability.

    if raw_reviews:  # Check whether the page contains any records.

        print("Available review fields:", sorted(raw_reviews[0].keys()))  # Display field names only.

    records = []  # Create a list for minimized research records.

    for review in raw_reviews:  # Inspect each returned rating.

        body = review.get("body")  # Inspect the text temporarily in memory.

        record = {  # Retain only fields required for feasibility checks.
            "review_id": review.get("id"),
            "rating": review.get("score"),
            "has_text": isinstance(body, str) and bool(body.strip()),
            "created_at": review.get("created"),
            "updated_at": review.get("modified")
        }

        records.append(record)  # Add the minimized record to the list.

    return records, data.get("next")  # Return minimized records and pagination information.


# Configure the execution mode.

parser = argparse.ArgumentParser()  # Create a command-line argument parser.

parser.add_argument("--extended", action="store_true")  # Enable optional pagination tests.

args = parser.parse_args()  # Read command-line arguments.


# Lesson 3.8 — Initial API test.

print("--- Mozilla API Practical Test ---")  # Print the experiment heading.

print("Test time (UTC):", datetime.now(timezone.utc).isoformat())  # Record the test time.

print("Target add-on:", ADDON_SLUG)  # Identify the target product.

first_page, next_url = fetch_page(API_URL, PARAMS)  # Retrieve the first page.

print("Records containing text:", sum(record["has_text"] for record in first_page))  # Count text-bearing reviews.



# Lesson 3.9 — Data quality and pagination tests.

def valid_review_id(value):  # Validate the rating identifier.

    return type(value) is int and value > 0


def parse_timestamp(value):  # Parse an ISO-style timestamp.

    if not isinstance(value, str):  # Reject missing or invalid timestamp types.

        return None

    try:  # Attempt timestamp conversion.

        return datetime.fromisoformat(value.replace("Z", "+00:00"))

    except ValueError:  # Handle invalid timestamp formats.

        return None


def summarize_quality(records):  # Calculate aggregate data quality metrics.

    total = len(records)  # Count received records.

    valid_ids = [record["review_id"] for record in records
                 if valid_review_id(record["review_id"])]  # Retain valid rating identifiers.

    duplicate_count = len(valid_ids) - len(set(valid_ids))  # Count repeated identifiers.

    text_count = sum(record["has_text"] for record in records)  # Count non-empty review texts.

    valid_ratings = sum(  # Count ratings within the expected range.
        type(record["rating"]) is int and 1 <= record["rating"] <= 5
        for record in records
    )

    created_times = [parse_timestamp(record["created_at"])
                     for record in records]  # Parse creation timestamps.

    modified_times = [parse_timestamp(record["updated_at"])
                      for record in records]  # Parse modification timestamps.

    valid_created = sum(value is not None for value in created_times)  # Count parseable timestamps.

    valid_modified = sum(value is not None for value in modified_times)  # Count parseable modification times.

    timezone_known = sum(  # Count creation times with explicit timezone information.
        value is not None and value.utcoffset() is not None
        for value in created_times
    )

    print("\n--- Data Quality Summary ---")  # Print the summary heading.

    print("Total records:", total)  # Display the sample size.

    print("Valid review IDs:", len(valid_ids))  # Display valid identifier count.

    print("Missing or invalid IDs:", total - len(valid_ids))  # Display invalid identifiers.

    print("Duplicate review IDs:", duplicate_count)  # Display duplicates.

    print("Non-empty review texts:", text_count)  # Display usable text count.

    print("Missing or empty texts:", total - text_count)  # Display unavailable texts.

    print("Valid ratings:", valid_ratings)  # Display valid rating count.

    print("Invalid ratings:", total - valid_ratings)  # Display invalid rating count.

    print("Parseable creation timestamps:", valid_created)  # Display valid creation times.

    print("Parseable modification timestamps:", valid_modified)  # Display valid modification times.

    print("Creation timestamps with timezone:", timezone_known)  # Inspect timezone availability.

    if total:  # Avoid dividing by zero.

        print(f"Text completeness: {text_count / total:.2%}")  # Calculate text completeness.

        print(f"Valid rating rate: {valid_ratings / total:.2%}")  # Calculate rating validity.

    else:

        print("Completeness rates: N/A")  # Report that no sample was available.


def get_review_ids(records):  # Extract a set of valid rating identifiers.

    return {record["review_id"] for record in records
            if valid_review_id(record["review_id"])}


# Start the data quality evaluation.

all_records = first_page.copy()  # Copy the initial page records.

if args.extended:  # Run additional tests only when explicitly requested.

    print("\n--- Pagination Test ---")  # Print the pagination heading.

    if isinstance(next_url, str) and next_url:  # Check whether a next-page URL exists.

        time.sleep(2)  # Pause briefly between requests.

        second_page, _ = fetch_page(next_url)  # Retrieve only one additional page.

        first_ids = get_review_ids(first_page)  # Extract first-page identifiers.

        second_ids = get_review_ids(second_page)  # Extract second-page identifiers.

        print("First-page records:", len(first_page))  # Display the first-page size.

        print("Second-page records:", len(second_page))  # Display the second-page size.

        print("Cross-page ID overlap:", len(first_ids & second_ids))  # Count shared identifiers.

        all_records.extend(second_page)  # Combine both pages for validation.

    else:

        print("No next page available.")  # Report the pagination limitation.


    print("\n--- Repeat Retrieval Test ---")  # Print the repeated access heading.

    time.sleep(2)  # Pause before the final request.

    repeated_page, _ = fetch_page(API_URL, PARAMS)  # Request the first page again.

    original_ids = get_review_ids(first_page)  # Extract identifiers from the initial request.

    repeated_ids = get_review_ids(repeated_page)  # Extract identifiers from the repeated request.

    print("Original unique IDs:", len(original_ids))  # Display the original identifier count.

    print("Repeated unique IDs:", len(repeated_ids))  # Display the repeated identifier count.

    print("Matching IDs:", len(original_ids & repeated_ids))  # Count repeated identifiers.

    print("Newly observed IDs:", len(repeated_ids - original_ids))  # Count newly observed identifiers.

    print("No longer observed IDs:", len(original_ids - repeated_ids))  # Count identifiers absent from the repeated page.


summarize_quality(all_records)  # Generate aggregate quality statistics.

print("\nTest completed. No raw review dataset saved.")  # Confirm the end of the experiment.


# Lesson 3.9 — Data quality and pagination tests.

def valid_review_id(value):  # Validate the rating identifier.

    return type(value) is int and value > 0


def parse_timestamp(value):  # Parse an ISO-style timestamp.

    if not isinstance(value, str):  # Reject missing or invalid timestamp types.

        return None

    try:  # Attempt timestamp conversion.

        return datetime.fromisoformat(value.replace("Z", "+00:00"))

    except ValueError:  # Handle invalid timestamp formats.

        return None


def summarize_quality(records):  # Calculate aggregate data quality metrics.

    total = len(records)  # Count received records.

    valid_ids = [record["review_id"] for record in records
                 if valid_review_id(record["review_id"])]  # Retain valid rating identifiers.

    duplicate_count = len(valid_ids) - len(set(valid_ids))  # Count repeated identifiers.

    text_count = sum(record["has_text"] for record in records)  # Count non-empty review texts.

    valid_ratings = sum(  # Count ratings within the expected range.
        type(record["rating"]) is int and 1 <= record["rating"] <= 5
        for record in records
    )

    created_times = [parse_timestamp(record["created_at"])
                     for record in records]  # Parse creation timestamps.

    modified_times = [parse_timestamp(record["updated_at"])
                      for record in records]  # Parse modification timestamps.

    valid_created = sum(value is not None for value in created_times)  # Count parseable timestamps.

    valid_modified = sum(value is not None for value in modified_times)  # Count parseable modification times.

    timezone_known = sum(  # Count creation times with explicit timezone information.
        value is not None and value.utcoffset() is not None
        for value in created_times
    )

    print("\n--- Data Quality Summary ---")  # Print the summary heading.

    print("Total records:", total)  # Display the sample size.

    print("Valid review IDs:", len(valid_ids))  # Display valid identifier count.

    print("Missing or invalid IDs:", total - len(valid_ids))  # Display invalid identifiers.

    print("Duplicate review IDs:", duplicate_count)  # Display duplicates.

    print("Non-empty review texts:", text_count)  # Display usable text count.

    print("Missing or empty texts:", total - text_count)  # Display unavailable texts.

    print("Valid ratings:", valid_ratings)  # Display valid rating count.

    print("Invalid ratings:", total - valid_ratings)  # Display invalid rating count.

    print("Parseable creation timestamps:", valid_created)  # Display valid creation times.

    print("Parseable modification timestamps:", valid_modified)  # Display valid modification times.

    print("Creation timestamps with timezone:", timezone_known)  # Inspect timezone availability.

    if total:  # Avoid dividing by zero.

        print(f"Text completeness: {text_count / total:.2%}")  # Calculate text completeness.

        print(f"Valid rating rate: {valid_ratings / total:.2%}")  # Calculate rating validity.

    else:

        print("Completeness rates: N/A")  # Report that no sample was available.


def get_review_ids(records):  # Extract a set of valid rating identifiers.

    return {record["review_id"] for record in records
            if valid_review_id(record["review_id"])}


# Start the data quality evaluation.

all_records = first_page.copy()  # Copy the initial page records.

if args.extended:  # Run additional tests only when explicitly requested.

    print("\n--- Pagination Test ---")  # Print the pagination heading.

    if isinstance(next_url, str) and next_url:  # Check whether a next-page URL exists.

        time.sleep(2)  # Pause briefly between requests.

        second_page, _ = fetch_page(next_url)  # Retrieve only one additional page.

        first_ids = get_review_ids(first_page)  # Extract first-page identifiers.

        second_ids = get_review_ids(second_page)  # Extract second-page identifiers.

        print("First-page records:", len(first_page))  # Display the first-page size.

        print("Second-page records:", len(second_page))  # Display the second-page size.

        print("Cross-page ID overlap:", len(first_ids & second_ids))  # Count shared identifiers.

        all_records.extend(second_page)  # Combine both pages for validation.

    else:

        print("No next page available.")  # Report the pagination limitation.


    print("\n--- Repeat Retrieval Test ---")  # Print the repeated access heading.

    time.sleep(2)  # Pause before the final request.

    repeated_page, _ = fetch_page(API_URL, PARAMS)  # Request the first page again.

    original_ids = get_review_ids(first_page)  # Extract identifiers from the initial request.

    repeated_ids = get_review_ids(repeated_page)  # Extract identifiers from the repeated request.

    print("Original unique IDs:", len(original_ids))  # Display the original identifier count.

    print("Repeated unique IDs:", len(repeated_ids))  # Display the repeated identifier count.

    print("Matching IDs:", len(original_ids & repeated_ids))  # Count repeated identifiers.

    print("Newly observed IDs:", len(repeated_ids - original_ids))  # Count newly observed identifiers.

    print("No longer observed IDs:", len(original_ids - repeated_ids))  # Count identifiers absent from the repeated page.


summarize_quality(all_records)  # Generate aggregate quality statistics.

print("\nTest completed. No raw review dataset saved.")  # Confirm the end of the experiment.

# Optional text-filtering feasibility test.

if not args.extended:  # Run the additional test only in basic mode.

    print("\n--- Text Filtering Test ---")  # Print the test heading.

    filtered_params = PARAMS.copy()  # Copy the original request parameters.

    filtered_params["filter"] = "without_empty_body"  # Exclude ratings without text.

    time.sleep(2)  # Pause before sending another request.

    filtered_records, _ = fetch_page(API_URL, filtered_params)  # Retrieve filtered ratings.

    summarize_quality(filtered_records)  # Evaluate the filtered sample.
    