
import requests  # Import the Requests library.
import pandas as pd  # Import Pandas for structured data analysis.

url = "http://127.0.0.1:8765/reviews"  # Define the API endpoint.

response = requests.get(url, timeout=10)  # Send an HTTP GET request with a timeout.

print("Status code:", response.status_code)  # Display the HTTP status code.
print("Response body:", response.text)  # Display the raw response body.

print("\n--- Query Parameters ---")  # Print a section heading.

params = {"limit": 2}  # Request a maximum of two reviews.

response = requests.get(
    url,  # Specify the API endpoint.
    params=params,  # Include the query parameters.
    timeout=10  # Set the network timeout.
)  # Finish the GET request.

print("Final URL:", response.url)  # Display the complete request URL.
print("Status code:", response.status_code)  # Display the HTTP status code.
print("Response body:", response.text)  # Display the response body.


# Lesson 3.4 — HTTP Headers and Status Codes

print("\n--- HTTP Headers ---")  # Print a section heading.

headers = {  # Create a dictionary of request headers.
    "Accept": "application/json",  # Request a JSON response.
    "User-Agent": "ReviewIngestionResearch/0.1"  # Identify the client application.
}  # Finish the headers dictionary.

response = requests.get(  # Send an HTTP GET request.
    url,  # Specify the API endpoint.
    params=params,  # Include the query parameters.
    headers=headers,  # Include the custom request headers.
    timeout=10  # Set the network timeout.
)  # Finish the GET request.

print("Final URL:", response.url)  # Display the complete request URL.

print("Status code:", response.status_code)  # Display the HTTP status code.

print("Request Headers:", response.request.headers)  # Display all sent request headers.

print("Response Headers:", response.headers)  # Display all received response headers.

print("Response Content-Type:", response.headers.get("Content-Type"))  # Inspect the response format.

response.raise_for_status()  # Raise an exception for HTTP errors.


# Lesson 3.4 — HTTP Error Handling

print("\n--- HTTP Error Handling ---")  # Print a section heading.

try:  # Attempt an HTTP request that may fail.

    error_response = requests.get(  # Send an intentionally invalid request.
        url,  # Specify the API endpoint.
        params={"limit": 5},  # Provide an invalid limit for testing.
        timeout=10  # Set the network timeout.
    )  # Finish the GET request.

    print("Status code:", error_response.status_code)  # Display the returned status code.

    error_response.raise_for_status()  # Raise an exception if an HTTP error occurs.

except requests.exceptions.HTTPError as error:  # Catch HTTP-related exceptions.

    print("HTTP Error:", error)  # Display the captured error message.

    print("Error response:", error_response.text)  # Display the server's error details.

except requests.exceptions.RequestException as error:  # Catch other request-related exceptions.

    print("Request Error:", error)  # Display the network or request error.

print("Program continues running.")  # Confirm that execution continues after error handling.



# Lesson 3.5 — JSON Parsing

print("\n--- JSON Parsing ---")  # Print a section heading.

data = response.json()  # Parse the JSON response into Python objects.

print("Raw response type:", type(response.text))  # Inspect the raw response type.

print("Parsed response type:", type(data))  # Inspect the parsed data type.

print("Available keys:", data.keys())  # Display all top-level dictionary keys.

print("Review count:", data["count"])  # Extract the reported review count.

reviews = data["results"]  # Extract the list of individual reviews.

print("Reviews type:", type(reviews))  # Inspect the review collection type.

print("First review type:", type(reviews[0]))  # Inspect the first review type.

print("First review:", reviews[0])  # Display the first review record.



# Lesson 3.5 — Extract Individual Reviews

print("\n--- Extract Individual Reviews ---")  # Print a section heading.

for review in reviews:  # Iterate through every review in the list.

    review_id = review.get("id")  # Extract the unique review identifier.

    rating = review.get("rating")  # Extract the customer rating.

    review_text = review.get("text")  # Extract the review text.

    created_at = review.get("created_at")  # Extract the creation timestamp.

    print("-" * 40)  # Print a separator between reviews.

    print("Review ID:", review_id)  # Display the review identifier.

    print("Rating:", rating)  # Display the customer rating.

    print("Review Text:", review_text)  # Display the customer review text.

    print("Created At:", created_at)  # Display the creation timestamp.



# Lesson 3.5 — Basic Data Quality Validation

print("\n--- Data Quality Validation ---")  # Print a section heading.

total_reviews = len(reviews)  # Count the number of received reviews.

review_ids = [review.get("id") for review in reviews]  # Extract all review identifiers.

non_missing_ids = [review_id for review_id in review_ids if review_id is not None]  # Exclude missing identifiers.

unique_ids = set(non_missing_ids)  # Create a set of unique identifiers.

duplicate_count = len(non_missing_ids) - len(unique_ids)  # Count repeated identifiers.

missing_id_count = sum(review_id is None for review_id in review_ids)  # Count missing identifiers.

missing_text_count = sum(  # Count missing or empty review texts.
    not isinstance(review.get("text"), str) or not review["text"].strip()  # Check text type and content.
    for review in reviews  # Evaluate every review record.
)  # Finish counting missing texts.

valid_rating_count = sum(  # Count reviews with valid ratings.
    type(review.get("rating")) is int and 1 <= review["rating"] <= 5  # Validate the rating type and range.
    for review in reviews  # Evaluate every review record.
)  # Finish counting valid ratings.

invalid_rating_count = total_reviews - valid_rating_count  # Count invalid or missing ratings.

print("Total reviews:", total_reviews)  # Display the total review count.

print("Duplicate IDs:", duplicate_count)  # Display the duplicate count.

print("Missing IDs:", missing_id_count)  # Display the missing identifier count.

print("Missing texts:", missing_text_count)  # Display the missing text count.

print("Valid ratings:", valid_rating_count)  # Display the valid rating count.

print("Invalid ratings:", invalid_rating_count)  # Display the invalid rating count.

print("Count matches:", data["count"] == total_reviews)  # Verify the reported record count.



# Lesson 3.5 — Convert Reviews to a DataFrame

print("\n--- Pandas DataFrame ---")  # Print a section heading.

df = pd.DataFrame(reviews)  # Convert the review list into a DataFrame.

print(df.to_string(index=False))  # Display the complete table without row indexes.

print("\nDataset shape:", df.shape)  # Display the number of rows and columns.

print("\nColumn types:")  # Print a heading for column data types.

print(df.dtypes)  # Display the data type of every column.

print("\nMissing values:")  # Print a heading for missing values.

print(df.isna().sum())  # Count missing values in each column.

print("\nAverage rating:", df["rating"].mean())  # Calculate the mean customer rating.


# Lesson 3.6 — API Authentication

print("\n--- API Authentication ---")  # Print a section heading.

private_url = "http://127.0.0.1:8765/private/reviews"  # Define the protected API endpoint.


# Test 1 — Request without authentication

unauthorized_response = requests.get(  # Send a request without a token.
    private_url,  # Specify the protected endpoint.
    timeout=10  # Set the network timeout.
)  # Finish the GET request.

print("Without token:", unauthorized_response.status_code)  # Display the status code.
print("Response:", unauthorized_response.text)  # Display the error response.


# Test 2 — Request with an incorrect token

wrong_headers = {  # Define incorrect authentication credentials.
    "Authorization": "Bearer wrong-token"  # Provide a fictional invalid token.
}  # Finish the headers dictionary.

wrong_response = requests.get(  # Send a request with an incorrect token.
    private_url,  # Specify the protected endpoint.
    headers=wrong_headers,  # Include the incorrect credentials.
    timeout=10  # Set the network timeout.
)  # Finish the GET request.

print("\nWith incorrect token:", wrong_response.status_code)  # Display the status code.
print("Response:", wrong_response.text)  # Display the error response.


# Test 3 — Request with the correct token

auth_headers = {  # Define valid authentication headers.
    "Accept": "application/json",  # Request a JSON response.
    "Authorization": "Bearer demo-token"  # Provide the correct fictional token.
}  # Finish the headers dictionary.

authorized_response = requests.get(  # Send an authenticated GET request.
    private_url,  # Specify the protected endpoint.
    params={"limit": 2},  # Request two review records.
    headers=auth_headers,  # Include valid authentication headers.
    timeout=10  # Set the network timeout.
)  # Finish the authenticated request.

print("\nWith correct token:", authorized_response.status_code)  # Display the status code.

authorized_response.raise_for_status()  # Check for HTTP errors.

authorized_data = authorized_response.json()  # Parse the authenticated response.

print("Authorized review count:", authorized_data["count"])  # Display the returned review count.

print("Authentication test completed.")  # Confirm the end of the authentication test.
