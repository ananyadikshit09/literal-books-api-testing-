
# Literal Books API Testing

CIS*4150 - Software Reliability and Testing

## Project Overview

This project uses automated black-box testing to evaluate the Literal Books GraphQL API. Python, pytest and Input Space Partitioning (ISP) are used to evaluate response correctness, input handling and error handling.

## Tested Operations

- `searchBookV2` - Search for books.
- `bookById` - Retrieve a book using its ID.
- `bookByIsbn` - Retrieve a book using its ISBN.

## Testing Approach

### Black-Box Testing

The test cases are designed using the external behaviour of the API without access to its internal source code. The API responses are compared against expected results.

### Input Space Partitioning (ISP)

Input Space Partitioning is used to guide test case selection based on input characteristics and blocks.

The test suite includes:

- Valid and invalid inputs.
- Existing and nonexistent values.
- Empty strings and whitespace.
- Special characters.
- Partial titles and different capitalization.
- Unicode and numeric strings.
- Missing required arguments.

The characteristics, blocks, test requirements and achieved coverage criterion are documented in the project report.

### Test Automation

The test suite contains 20 executable test scripts:

- 10 book search tests.
- 10 book lookup tests.

Python and the requests library are used to send GraphQL requests. Pytest assertions automatically compare actual results against expected results.

### Test Oracles

Test oracles determine whether a test passes or fails by comparing actual and expected results.

The test suite checks:

- HTTP status codes.
- JSON response structure.
- Expected book information.
- Book IDs and ISBN values.
- GraphQL errors.
- Response data types.

### Controllability and Observability

Controllability is achieved by supplying specific input values through GraphQL queries and variables.

Observability is achieved by examining HTTP status codes, JSON response data and GraphQL error messages.

## Project Structure

- `tests/test_book_search.py` - Book search tests.
- `tests/test_book_lookup.py` - Book lookup tests.
- `tests/conftest.py` - API recording configuration.
- `tests/cassettes/` - 20 recorded API interactions.
- `evidence/` - Test execution results.
- `requirements.txt` - Pinned dependency versions.
- `check_api.py` - Initial API connectivity check.

## Requirements

- Python 3.12
- pytest
- requests
- pytest-recording
- VCR.py

## Setup

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## API Recording

Record live API requests and responses when cassettes do not already exist:

```bash
python -m pytest tests/ -v --record-mode=once
```

The recorded interactions are stored in `tests/cassettes/` as YAML files.

If the recordings already exist, this command replays them.

## Offline Testing

Execute the test suite using recorded API responses while blocking live network access:

```bash
python -m pytest tests/ -v --record-mode=none --block-network
```

## Test Results

Results obtained on December 1, 2026:

| Execution | Total | Passed | Failed | Execution Time |
|---|---:|---:|---:|---:|
| Initial baseline | 20 | 19 | 1 | 8.58s |
| Live API recording | 20 | 19 | 1 | 8.66s |
| Offline replay 1 | 20 | 19 | 1 | 0.22s |
| Offline replay 2 | 20 | 19 | 1 | 0.22s |
| Offline replay 3 | 20 | 19 | 1 | 0.21s |

The test suite achieved a 95% pass rate. All 20 test outcomes remained consistent across the recorded executions.

## Potential API Defect

Test case: `test_lookup_empty_isbn`

| Property | Description |
|---|---|
| Operation | bookByIsbn |
| Test case value | Empty ISBN string |
| Expected result | No matching book or a GraphQL error |
| Actual result | A book titled "Chasing River" with a null ISBN |
| HTTP status | 200 |
| Test outcome | Failed |

The test oracle is based on the expected purpose of an ISBN lookup. An empty ISBN does not identify a specific book.

Since the API returned a book with a null ISBN instead of the expected result, the test failed. This behaviour was reproduced through live testing and offline replay.

The exact handling of empty ISBN values is not explicitly established by the available API requirements. Therefore, this behaviour is identified as a potential defect rather than a confirmed fault.

The original assertion is preserved. One test failure and a non-zero pytest exit code are expected when replaying the recorded test suite.

## Reproducibility

Pytest-recording and VCR.py are used to record and replay actual HTTP requests and responses.

Requests are matched using:

- HTTP method.
- Request URI.
- Request body.

All 20 test cases have recorded API interactions. Dependency versions are pinned in `requirements.txt`.

Offline replay allows the test suite to execute independently of the live API's availability.

## Limitations

- The live API depends on external service availability and changing book data.
- The internal API source code is unavailable.
- Internal statement, branch and path coverage cannot be measured.
- Some test oracles verify response structure rather than complete data correctness.
- Offline replay evaluates recorded responses rather than the current behaviour of the live API.
- Passing tests do not guarantee the absence of faults.

## Testing Evidence

Test execution results are stored in the `evidence/` directory.

## Course Concepts

The testing approach applies concepts from Introduction to Software Testing, Second Edition, by Paul Ammann and Jeff Offutt:

- Chapter 2 - Model-Driven Test Design.
- Chapter 3 - Test Automation.
- Chapter 6 - Input Space Partitioning.

## Contributors

- Silvia Abdel Malek
- Ananya Dikshit
