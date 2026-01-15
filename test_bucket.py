# test_bucket.py
import time
from token_bucket import TokenBucket

def test_basic_allow_deny():
    """
    Test that bucket allows requests when it has tokens,
    and denies requests when empty.
    """
    print("=" * 50)
    print("TEST 1: Basic Allow/Deny")
    print("=" * 50)
    
    # SETUP: Create bucket with 3 tokens max, refills at 1/second
    bucket = TokenBucket(capacity=3, refill_rate=1)
    
    # CHECK: Bucket should start full (3 tokens)
    initial_tokens = bucket.get_tokens()
    print(f"Initial tokens: {initial_tokens}")
    assert initial_tokens == 3.0, f"Expected 3.0, got {initial_tokens}"
    
    # ACTION: Make 3 requests (should all be allowed)
    print("\nMaking 3 requests...")
    for i in range(3):
        result = bucket.allow_request()
        print(f"  Request {i+1}: {'✅ ALLOWED' if result else '❌ DENIED'}")
        assert result == True, f"Request {i+1} should be allowed"
    
    # CHECK: Bucket should now be empty
    remaining = bucket.get_tokens()
    print(f"\nRemaining tokens: {remaining}")
    assert remaining < 0.0001, f"Expected ~0.0, got {remaining}"
    # Or
    assert abs(remaining) < 0.0001, f"Expected ~0.0, got {remaining}"
        
    # ACTION: Make 4th request (should be DENIED - no tokens!)
    print("\nMaking 4th request (should fail)...")
    result = bucket.allow_request()
    print(f"  Request 4: {'✅ ALLOWED' if result else '❌ DENIED'}")
    assert result == False, "Request 4 should be denied (bucket empty)"
    
    print("\n✅ TEST 1 PASSED!\n")

  # Run the test
    if __name__ == "__main__":
        print("\n🧪 TESTING TOKEN BUCKET\n")
        
        try:
            test_basic_allow_deny()
            
            print("=" * 50)
            print("🎉 ALL TESTS PASSED!")
            print("=" * 50)
            
        except AssertionError as e:
            print(f"\n❌ TEST FAILED!")
            print(f"Error: {e}\n")
        
def test_high_capacity_refill():
    """
    Test a bucket with 25 tokens capacity, refilling at 5 tokens/sec.
    """
    print("=" * 50)
    print("TEST: High Capacity (25 tokens, 5/sec refill)")
    print("=" * 50)
    
    # ARRANGE: Setup with constants
    CAPACITY = 25
    REFILL_RATE = 5.0  # tokens per second
    TOLERANCE = 0.1  # 10% tolerance for timing
    
    bucket = TokenBucket(capacity=CAPACITY, refill_rate=REFILL_RATE)
    
    print(f"Capacity: {CAPACITY} tokens")
    print(f"Refill rate: {REFILL_RATE} tokens/sec")
    print(f"Refill time for full bucket: {CAPACITY/REFILL_RATE:.1f} seconds")
    
    # TEST 1: Initial state
    initial_tokens = bucket.get_tokens()
    print(f"\n1. Initial state: {initial_tokens:.1f} tokens")
    assert abs(initial_tokens - CAPACITY) < 0.001, f"Should start with {CAPACITY} tokens"
    
    # TEST 2: Use all tokens in batches
    print("\n2. Using tokens in batches...")
    
    # Batch 1: 10 tokens
    for i in range(10):
        assert bucket.allow_request() == True
    remaining = bucket.get_tokens()
    print(f"   After 10 requests: {remaining:.1f} tokens")
    assert abs(remaining - 15) < 0.001, f"Should have 15 tokens"
    
    # Batch 2: 10 more tokens
    for i in range(10):
        assert bucket.allow_request() == True
    remaining = bucket.get_tokens()
    print(f"   After 20 requests: {remaining:.1f} tokens")
    assert abs(remaining - 5) < 0.001, f"Should have 5 tokens"
    
    # Batch 3: Last 5 tokens
    for i in range(5):
        assert bucket.allow_request() == True
    remaining = bucket.get_tokens()
    print(f"   After 25 requests: {remaining:.1f} tokens")
    assert abs(remaining) < 0.001, f"Should be empty, got {remaining}"
    
    # TEST 3: Deny when empty
    assert bucket.allow_request() == False
    print("   ✅ 26th request correctly denied")
    
    # TEST 4: Refill over time
    print("\n3. Testing refill timing...")
    
    # Wait 2 seconds → should get 10 tokens
    print("   Waiting 2 seconds...")
    time.sleep(2)
    tokens_after_2s = bucket.get_tokens()
    print(f"   Tokens after 2 seconds: {tokens_after_2s:.1f}")
    assert 10 - TOLERANCE < tokens_after_2s < 10 + TOLERANCE, f"Should have ~10 tokens"
    
    # Wait 2 more seconds → should get 10 more = 20 total
    print("   Waiting 2 more seconds...")
    time.sleep(2)
    tokens_after_4s = bucket.get_tokens()
    print(f"   Tokens after 4 seconds: {tokens_after_4s:.1f}")
    # CRITICAL FIX: 10 + 10 = 20 tokens, not 30!
    assert 20 - TOLERANCE < tokens_after_4s < 20 + TOLERANCE, f"Should have ~20 tokens"
    
    # TEST 5: Burst capacity
    print("\n4. Testing burst capacity...")
    
    # Use up the 20 tokens
    for i in range(20):
        assert bucket.allow_request() == True
    assert bucket.allow_request() == False  # Should be empty now
    
    # Wait 5 seconds to completely refill to 25 tokens
    time.sleep(5)
    
    # Should be able to burst 25 requests
    burst_allowed = 0
    for i in range(30):
        if bucket.allow_request():
            burst_allowed += 1
        else:
            break
    print(f"   Burst allowed after full refill: {burst_allowed} requests")
    assert burst_allowed == CAPACITY, f"Should allow {CAPACITY} burst requests"
    
    # TEST 6: Wait time calculations
    print("\n5. Testing wait time calculations...")
    
    # Wait time when empty (after burst)
    wait_empty = bucket.get_wait_time()
    print(f"   Wait time when empty: {wait_empty:.3f} seconds")
    expected_wait = 1.0 / REFILL_RATE  # 0.2 seconds for 1 token
    assert abs(wait_empty - expected_wait) < 0.05, f"Should wait ~{expected_wait}s"
    
    # Partial refill test
    time.sleep(0.1)
    wait_partial = bucket.get_wait_time()
    print(f"   Wait time after 0.1s: {wait_partial:.3f} seconds")
    # Had 0, waited 0.1s at 5/sec = 0.5 tokens, need 0.5 more = 0.1s wait
    assert 0.08 < wait_partial < 0.12, f"Should wait ~0.1s"
    
    print("\n" + "=" * 50)
    print("✅ HIGH CAPACITY TEST PASSED!")
    print("=" * 50)

# call function 
if __name__ == "__main__":
    print("\n🧪 TESTING HIGH CAPACITY TOKEN BUCKET\n")
    
    try:
        test_high_capacity_refill()
        
        print("=" * 50)
        print("🎉 HIGH CAPACITY TEST PASSED!")
        print("=" * 50)
        
    except AssertionError as e:
        print(f"\n❌ TEST FAILED!")
        print(f"Error: {e}\n")
    except Exception as e:
        print(f"\n⚠️  Unexpected error: {type(e).__name__}: {e}")
