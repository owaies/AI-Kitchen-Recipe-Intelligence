# Kitchen Local Testing Guide

## Backend

Use the Python environment described in the repository requirements and run the backend tests under backend/tests/.

## Recipe checks

Exercise minimum and maximum pantry sizes, dietary-preference limits, cooking-time bounds, empty values, and invalid expiry-date formats. Test both synchronous and streaming generation error paths. Confirm both generation modes use the same prompt and explicitly prohibit ingredients that conflict with the selected dietary preferences. Simulate a structured-output 400 followed by a transient compatibility-request 503, then a successful retry; confirm the retry uses the compatibility response status rather than prematurely abandoning the model.

OpenRouter retry configuration is bounded to 0–3 retries per model. The default remains one retry. Run `pytest backend/tests/test_settings_validation.py` to verify accepted and rejected values without requiring provider credentials.

## Frontend smoke path

Sign in, add pantry ingredients, review expiry information, generate a recipe, inspect missing ingredients, and verify the meal-planning and shopping-list flows still render after a failed AI request.

Record verified behavior in tests or documentation rather than assuming that a model response implies the workflow succeeded.


## OpenRouter response parsing regression

The recipe-generation service must handle successful HTTP responses whose bodies are not valid JSON. The non-streaming path should raise the controlled `OpenRouterError` rather than leaking a JSON decoder exception from the API route.

Run the focused backend tests with:

```bash
cd backend
pytest tests/test_recipes.py -q
```

The malformed-response test uses a mocked provider response and does not require an OpenRouter API key.
