# Rate Limiter API

## Project Overview
A distributed rate limiting service built with FastAPI. This project demonstrates production-grade backend engineering skills including API design, caching, distributed systems, and deployment.

---

## Day 1 - FastAPI Basics ✅

**Date:** January 10, 2026  
**Time spent:** ~90 minutes

### What I built:
- Basic FastAPI server with `/health` endpoint
- Returns: `{"message": "healthy"}`
- Auto-generated API documentation at `/docs`

### My code:
```python
from fastapi import FastAPI 

app = FastAPI()

@app.get('/health')
async def health_check():
    return {"message": "healthy"}
```

### How to run:
```bash
# Activate virtual environment
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Start server
uvicorn main:app --reload

# Test endpoints
http://localhost:8000/health  # Health check
http://localhost:8000/docs    # Interactive docs
```

---

## Key Takeaways (Day 1)

### 1. FastAPI = Framework for Building APIs
- FastAPI handles HTTP requests/responses automatically
- Converts Python dictionaries to JSON without manual work
- Generates interactive documentation at `/docs` (Swagger UI)
- Similar to how React is a framework for frontends, FastAPI is for backends

### 2. HTTP Methods Define Actions, Not URLs
- `@app.get('/health')` means: "Handle GET requests at /health"
- The `.get()` is the HTTP method (read data)
- The `'/health'` is the URL path (can be anything)
- Same path can have different methods: GET /users (read), POST /users (create)

### 3. Decorators Connect URLs to Functions
- `@app.get('/health')` is a decorator that registers a route
- When someone visits `/health`, FastAPI calls `health_check()` function
- The function's return value becomes the HTTP response
- This is how routing works - mapping URLs to code

### 4. Async Makes APIs Handle Multiple Requests Efficiently
- `async def` allows server to handle other requests while waiting
- Important for database calls, API calls, file operations
- Not critical for simple returns, but good practice
- Real-world APIs serve thousands of requests simultaneously

### 5. Development Tools Matter
- `uvicorn main:app --reload` runs the server with auto-reload
- Virtual environments (`venv`) isolate project dependencies
- `localhost:8000` = testing on your own computer
- `/docs` endpoint = free interactive API testing (no Postman needed)

---

## What was confusing:
- Initially confused about `.get()` vs the path - thought they had to match
- Didn't understand why we need uvicorn (thought Python could run it directly)
- The `async` keyword seemed mysterious at first

## What clicked:
- Decorators are just labels that tell FastAPI "when someone visits X, run Y"
- FastAPI does all the hard work (parsing requests, converting to JSON, etc.)
- The auto-generated `/docs` page is incredibly useful for testing

## Questions for later:
- How does FastAPI handle multiple requests at the same time?
- What happens if my function crashes - does the whole server go down?
- How do I accept data FROM the user (not just return data)?

---

## Technical Details

### localhost vs 127.0.0.1
- Both refer to "this computer"
- `localhost` is a hostname that resolves to `127.0.0.1`
- Port 8000 is FastAPI convention (could use any port)

### Why virtual environment?
- Isolates project dependencies
- Different projects can use different package versions
- Keeps system Python clean
- Industry standard practice

### HTTP Status Codes
- `200 OK` - Request succeeded (what `/health` returns)
- `404 Not Found` - Endpoint doesn't exist
- `500 Internal Server Error` - Code crashed

---

## Next Steps (Day 2)
- Learn request validation with Pydantic
- Accept POST requests with JSON body
- Validate API keys and endpoints
- Handle errors properly

---

## Resources Used
- FastAPI Docs: https://fastapi.tiangolo.com/tutorial/first-steps/
- HTTP Methods: https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods

---

## AI/ML Learning (Postponed to Day 2)
Will watch 3Blue1Brown neural networks video tomorrow.