#!/usr/bin/env python3
"""
Test script to demonstrate NovaBatch Nova testing functionality
"""

import sys
import os

# Add the current directory to the path so we can import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from prompt_to_jsonl import test_prompt_with_bedrock

def test_with_nova_lite():
    """Test with Amazon Nova Lite model"""
    print("=== Testing with Amazon Nova Lite ===")
    
    result = test_prompt_with_bedrock(
        model_id="amazon.nova-lite-v1:0",
        prompt="Explain what an Amazon VPC is in one sentence.",
        max_tokens=100,
        temperature=0.3
    )
    
    if result["success"]:
        print("=== PROMPT TEST SUCCESS ===")
        print(f"Model: {result['model_id']}")
        print(f"Prompt: {result['prompt']}")
        print(f"Response: {result['response']}")
        return True
    else:
        print("=== PROMPT TEST FAILED ===")
        print(f"Model: {result['model_id']}")
        print(f"Error Code: {result['error_code']}")
        print(f"Error Message: {result['error_message']}")
        return False

def test_with_nova_pro():
    """Test with Amazon Nova Pro model"""
    print("\n=== Testing with Amazon Nova Pro ===")
    
    result = test_prompt_with_bedrock(
        model_id="amazon.nova-pro-v1:0",
        prompt="Write a Python function to calculate fibonacci numbers.",
        system="You are a helpful Python programming assistant.",
        max_tokens=200,
        temperature=0.1
    )
    
    if result["success"]:
        print("=== PROMPT TEST SUCCESS ===")
        print(f"Model: {result['model_id']}")
        print(f"Prompt: {result['prompt']}")
        if result.get('system'):
            print(f"System: {result['system']}")
        print(f"Response: {result['response']}")
        return True
    else:
        print("=== PROMPT TEST FAILED ===")
        print(f"Model: {result['model_id']}")
        print(f"Error Code: {result['error_code']}")
        print(f"Error Message: {result['error_message']}")
        return False

def test_with_nova_micro():
    """Test with Amazon Nova Micro model"""
    print("\n=== Testing with Amazon Nova Micro ===")
    
    result = test_prompt_with_bedrock(
        model_id="amazon.nova-micro-v1:0",
        prompt="What are the benefits of using AWS Lambda?",
        max_tokens=150,
        temperature=0.5
    )
    
    if result["success"]:
        print("=== PROMPT TEST SUCCESS ===")
        print(f"Model: {result['model_id']}")
        print(f"Prompt: {result['prompt']}")
        print(f"Response: {result['response']}")
        return True
    else:
        print("=== PROMPT TEST FAILED ===")
        print(f"Model: {result['model_id']}")
        print(f"Error Code: {result['error_code']}")
        print(f"Error Message: {result['error_message']}")
        return False

def test_invalid_model():
    """Test with an invalid (non-Nova) model to ensure validation works"""
    print("\n=== Testing Model Validation (should fail) ===")
    
    result = test_prompt_with_bedrock(
        model_id="invalid.model-v1:0",
        prompt="This should fail validation",
        max_tokens=50,
        temperature=0.1
    )
    
    if not result["success"] and result["error_code"] == "InvalidModel":
        print("=== VALIDATION TEST SUCCESS ===")
        print(f"Model: {result['model_id']}")
        print(f"Error Code: {result['error_code']}")
        print(f"Error Message: {result['error_message']}")
        print("✓ Correctly rejected non-Nova model")
        return True
    else:
        print("=== VALIDATION TEST FAILED ===")
        print("✗ Should have rejected non-Nova model")
        return False

def main():
    """Run all tests"""
    print("Testing Nova model integration with AWS Bedrock...")
    print("Make sure you have AWS credentials configured and access to Nova models!")
    
    success = True
    
    # Test with different Nova models
    success &= test_with_nova_lite()
    success &= test_with_nova_pro()
    success &= test_with_nova_micro()
    
    # Test validation
    success &= test_invalid_model()
    
    if success:
        print("\n=== ALL TESTS PASSED ===")
        print("The Nova testing integration is working correctly!")
    else:
        print("\n=== SOME TESTS FAILED ===")
        print("Check your AWS credentials and Nova model access.")
        sys.exit(1)

if __name__ == "__main__":
    main()
