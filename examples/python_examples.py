#!/usr/bin/env python3
"""
Python examples for using the NovaBatch module programmatically
"""

import sys
import os
import json

# Add the parent directory to the path so we can import the module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from prompt_to_jsonl import (
    test_prompt_with_bedrock,
    build_json,
    generate_record_id,
    format_nova_prompt_for_test
)

def example_test_nova_models():
    """Example of testing Nova models programmatically"""
    print("=== Testing Nova Models Programmatically ===")
    
    # Test with Nova Lite
    print("\n1. Testing Nova Lite...")
    result = test_prompt_with_bedrock(
        model_id="amazon.nova-lite-v1:0",
        prompt="What is Amazon DynamoDB?",
        max_tokens=100,
        temperature=0.3
    )
    
    if result["success"]:
        print(f"✓ Success: {result['response'][:100]}...")
    else:
        print(f"✗ Failed: {result['error_message']}")
    
    # Test with Nova Pro and system prompt
    print("\n2. Testing Nova Pro with system prompt...")
    result = test_prompt_with_bedrock(
        model_id="amazon.nova-pro-v1:0",
        prompt="Write a Python function to validate email addresses",
        system="You are a Python developer. Provide clean, well-documented code.",
        max_tokens=150,
        temperature=0.1
    )
    
    if result["success"]:
        print(f"✓ Success: {result['response'][:100]}...")
    else:
        print(f"✗ Failed: {result['error_message']}")

def example_generate_jsonl_programmatically():
    """Example of generating JSONL programmatically"""
    print("\n=== Generating JSONL Programmatically ===")
    
    # Generate a single record
    print("\n1. Generating single record...")
    record_json = build_json(
        record_id="CUSTOM001",
        prompt="Explain the concept of AWS Well-Architected Framework",
        system="You are an AWS solutions architect.",
        images=None,
        videos=None,
        documents=None,
        label_media=False,
        place_media_first=True
    )
    
    print(f"✓ Generated record: {record_json[:100]}...")
    
    # Generate multiple records with custom IDs
    print("\n2. Generating multiple records...")
    records = []
    prompts = [
        "What is AWS CloudTrail?",
        "Explain AWS Config rules",
        "Describe AWS Systems Manager"
    ]
    
    for i, prompt in enumerate(prompts, start=1):
        record_id = generate_record_id("RULE", i, 3)
        record_json = build_json(
            record_id=record_id,
            prompt=prompt,
            system="You are an AWS compliance expert.",
            images=None,
            videos=None,
            documents=None,
            label_media=False,
            place_media_first=True
        )
        records.append(record_json)
    
    print(f"✓ Generated {len(records)} records")
    
    # Save to file
    with open("programmatic_output.jsonl", "w") as f:
        for record in records:
            f.write(record + "\n")
    
    print("✓ Saved to programmatic_output.jsonl")

def example_format_prompts():
    """Example of formatting prompts for Nova models"""
    print("\n=== Formatting Prompts for Nova ===")
    
    # Format a simple prompt
    print("\n1. Simple prompt formatting...")
    formatted = format_nova_prompt_for_test(
        prompt="What is AWS Lambda?",
        system=None
    )
    print(f"✓ Formatted prompt: {json.dumps(formatted, indent=2)}")
    
    # Format a prompt with system instruction
    print("\n2. Prompt with system instruction...")
    formatted = format_nova_prompt_for_test(
        prompt="Create a security checklist for AWS accounts",
        system="You are a security expert. Be thorough and practical."
    )
    print(f"✓ Formatted prompt: {json.dumps(formatted, indent=2)}")

def example_batch_processing():
    """Example of batch processing with custom logic"""
    print("\n=== Batch Processing Example ===")
    
    # Simulate reading prompts from a file
    prompts = [
        "Explain AWS IAM best practices",
        "Describe VPC peering configuration",
        "What are the benefits of AWS Organizations?",
        "How to implement least privilege access?",
        "Explain AWS CloudFormation drift detection"
    ]
    
    print(f"\nProcessing {len(prompts)} prompts...")
    
    # Generate records with custom formatting
    records = []
    for i, prompt in enumerate(prompts, start=1):
        # Custom record ID format
        record_id = f"SECURITY_{i:03d}"
        
        # Add system prompt for security-related questions
        system = "You are a security and compliance expert." if "security" in prompt.lower() or "iam" in prompt.lower() else None
        
        record_json = build_json(
            record_id=record_id,
            prompt=prompt,
            system=system,
            images=None,
            videos=None,
            documents=None,
            label_media=False,
            place_media_first=True
        )
        records.append(record_json)
    
    # Save batch output
    with open("batch_security.jsonl", "w") as f:
        for record in records:
            f.write(record + "\n")
    
    print(f"✓ Generated {len(records)} security-focused records")
    print("✓ Saved to batch_security.jsonl")

def main():
    """Run all examples"""
    print("Running prompt_to_jsonl Python examples...")
    print("Make sure you have AWS credentials configured for testing!")
    
    try:
        # Run examples
        example_format_prompts()
        example_generate_jsonl_programmatically()
        example_batch_processing()
        
        # Only run Nova testing if credentials are available
        try:
            example_test_nova_models()
        except Exception as e:
            print(f"\n⚠️  Skipping Nova testing (credentials may not be configured): {e}")
        
        print("\n=== All examples completed successfully ===")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
