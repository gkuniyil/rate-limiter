from fastapi import FastAPI ,  HTTPException
from pydantic import BaseModel, Field
from token_bucket import TokenBucket  # ← Import your class

app = FastAPI()

@app.get('/health')  #tells FastAPI "when someone visits / with a GET request, run the function below
async def health_check():  #Defines a function named root that can handle asynchronous operations for speed 
  return {"message" : "healthy"} #returns message from dictionary as a json 
'''
If api_key is less than 10 characters → Error
If endpoint is empty → Error
If fields are missing → Error
'''

class Item(BaseModel):
  api_key: str = Field(..., min_length = 10)
  endpoint: str = Field(..., min_length = 1)

rate_limiters = {}

@app.post('/check_limit/')
async def check_limit(request: Item):
  #Check if this api_key has a bucket, and if not create one
  if request.api_key not in rate_limiters:
    #new bucket: 100 capacity, refills at 100/60 per second
    rate_limiters[request.api_key] = TokenBucket(100, 100/60)

  #get the bucket for this request 
  bucket = rate_limiters[request.api_key]

  #check if the user request for the bucket is allowed 
  if bucket.allow_request():
    return {
            "allowed": True,
            "api_key": request.api_key,
            "endpoint": request.endpoint,
            "remaining": int(bucket.get_tokens()),  # How many tokens left
            "limit": 100,
            "reset_in": bucket.get_wait_time()  # Seconds until refill
        }
  else: 
    # denied so return 429 error
        wait_time = bucket.get_wait_time()
        raise HTTPException(
            status_code=429,
            detail={
                "error": "Rate limit exceeded",
                "message": f"Too many requests. Try again in {wait_time:.1f} seconds",
                "limit": 100,
                "remaining": 0,
                "reset_in": wait_time
            }
        )