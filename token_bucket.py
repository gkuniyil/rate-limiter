# token_bucket.py
import time

class TokenBucket:
    """Token bucket algorithm for rate limiting."""
    
    def __init__(self, capacity: int, refill_rate: float):
        # YOUR CODE HERE
        self.capacity = capacity
        # Start with bucket full bc User hasn't made any requests yet, so they get full allowance
        self.tokens = float(capacity)
        self.refill_rate = refill_rate
        #Track when we last updated the bucket
        self.last_refill = time.time()
    
    def _refill(self):
      # current time 
      now = time.time()

      # Calculate how many seconds passed since last refill
      time_passed = now - self.last_refill
      
      # ADD THIS LINE: Prevent tiny floating-point time differences
      if time_passed < 0.000001:  # Less than 1 microsecond
          return  # Skip refill for tiny time differences
      
      # Calculate how many tokens to add
      tokens_to_add = time_passed * self.refill_rate
      
      # min(capacity, current + new) ensures we do not go over capacity 
      self.tokens = min(self.capacity, self.tokens + tokens_to_add)
      
      # Update last_refill to now
      self.last_refill = now
      
    def allow_request(self, tokens: int = 1) -> bool:
        #always refill so that token count is accurately based on time 
        self._refill()
        
        # Check if we have enough tokens for this request and subtract if we do 
        if self.tokens >= tokens:
            self.tokens -= tokens
            return True  # enough tokens 
        else:
            # Not enough tokens, deny request
            return False
    
    def get_tokens(self) -> float:
        #shows user how many tokens are remaining 
        # Refill to get current, accurate count
        self._refill()
        
        # Return number of tokens currently available
        return self.tokens
  
    def get_wait_time(self) -> float:
        #calculates how long until tokens are ready 

        self._refill()
        
        #already have enough tokens, so continue 
        if self.tokens >= 1:
            return 0.0
        
        # Calculate time needed to get 1 token
        tokens_needed = 1 - self.tokens  # How many more tokens we need
        wait_time = tokens_needed / self.refill_rate
        
        return wait_time
  