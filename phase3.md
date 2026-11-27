# PHASE 3: OPENSKY NETWORK API INTEGRATION

Project: Real-Time Flight Movement and Weather Analytics System – BLR

Project path:

/mnt/d/FLIGHT

Phase 1 and Phase 2 are completed successfully.

## 1. OBJECTIVE

Integrate the OpenSky Network REST API into the project and establish a working connection to retrieve real-time aircraft information around Kempegowda International Airport, Bengaluru (BLR).

Official API documentation:

https://openskynetwork.github.io/opensky-api/rest.html

## 2. AUTHENTICATION

Implement OAuth2 Client Credentials authentication.

Token endpoint:

https://auth.opensky-network.org/auth/realms/opensky-network/protocol/openid-connect/token

Flight data endpoint:

https://opensky-network.org/api/states/all

Read credentials securely from the existing .env file:

OPENSKY_CLIENT_ID
OPENSKY_CLIENT_SECRET

Never hardcode credentials.

Never print credentials or access tokens.

Implement:

- OAuth2 token generation.
- Token expiry handling.
- Automatic token refresh.
- HTTP error handling.
- Connection timeout.
- Retry handling.
- Proper logging.

If the credentials are missing, instruct me to configure them manually. Never invent credentials.

## 3. ENVIRONMENT CONFIGURATION

Use existing configuration values:

AIRPORT_CODE=BLR
AIRPORT_LATITUDE=13.1986
AIRPORT_LONGITUDE=77.7066

Use the following initial geographical bounding box:

Latitude minimum: 12.8
Latitude maximum: 13.6
Longitude minimum: 77.3
Longitude maximum: 78.1

Retrieve aircraft within this geographical area.

Do not retrieve unnecessary global flight data.

## 4. DATA TO RETRIEVE

Retrieve available aircraft state-vector information.

Extract and appropriately label:

- ICAO24
- Callsign
- Origin country
- Time position
- Last contact
- Longitude
- Latitude
- Barometric altitude
- On-ground status
- Velocity
- True track
- Vertical rate
- Geometric altitude
- Squawk
- Position source

Handle null and missing values safely.

Do not assume every aircraft has every field.

## 5. PROJECT IMPLEMENTATION

Create the following modules:

producers/
    opensky_auth.py
    opensky_client.py

tests/
    test_opensky_auth.py
    test_opensky_client.py

docs/
    opensky_api_documentation.md

Keep the implementation modular.

Use the existing installed dependencies.

Do not introduce unnecessary libraries.

## 6. API TESTING

Create a test script that:

1. Loads the .env configuration.
2. Authenticates with OpenSky.
3. Obtains an access token.
4. Calls the states/all endpoint with the BLR bounding box.
5. Receives the JSON response.
6. Extracts available aircraft records.
7. Validates the response structure.
8. Prints the total number of detected aircraft.
9. Displays a maximum of 10 aircraft records in a readable table.

The script must make a limited number of API calls.

Handle:

- HTTP 200
- HTTP 401
- HTTP 403
- HTTP 429
- HTTP 500
- Network timeouts
- Empty responses

For HTTP 401, refresh the token and retry once.

For HTTP 429, respect the server-provided retry information. Do not repeatedly call the API.

## 7. DATA OUTPUT

Save a sanitized sample response to:

data/sample/opensky_sample.json

Do not save credentials or access tokens.

Create the required directories if necessary.

The sample should contain only aircraft data and response metadata.

## 8. TESTING REQUIREMENTS

Run:

- Authentication tests.
- API client tests.
- Response validation tests.
- Error-handling tests.

Mock network responses for unit tests.

Separately execute one controlled live API integration test using my configured credentials.

Do not claim the live API works unless an actual successful response is received.

## 9. IMPORTANT RESTRICTIONS

- Do not create the Kafka producer yet.
- Do not start Kafka.
- Do not create Kafka topics.
- Do not modify PostgreSQL.
- Do not create the database.
- Do not start Docker.
- Do not modify Superset.
- Do not modify REALTIMEWEATHER.
- Do not expose secrets.
- Do not use mock data as proof of live API connectivity.

## 10. FINAL VERIFICATION REPORT

After implementation, report:

1. Authentication status.
2. API connection status.
3. Number of aircraft retrieved.
4. Available aircraft fields.
5. Sample JSON output location.
6. Unit test results.
7. Live API test results.
8. Any API limitations or errors.

STOP AFTER PHASE 3.

Wait for my approval before Phase 4.