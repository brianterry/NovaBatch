#!/usr/bin/env python3
"""
Simple example demonstrating JSONL generation without requiring boto3
"""

import sys
import os

# Add the parent directory to the path so we can import the module
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import only the functions that don't require boto3
from prompt_to_jsonl import build_json, generate_record_id

def main():
    """Generate sample JSONL records"""
    print("=== Simple JSONL Generation Example ===")
    print("This example shows JSONL generation without requiring AWS credentials")
    print("")
    
    # Example 1: Single record
    print("1. Single record example:")
    single_record = build_json(
        record_id="SINGLE001",
        prompt="What is Amazon S3?",
        system="You are an AWS expert. Provide a clear, concise explanation.",
        images=None,
        videos=None,
        documents=None,
        label_media=False,
        place_media_first=True
    )
    print(single_record)
    print("")
    
    # Example 2: Record with images
    print("2. Record with images example:")
    image_record = build_json(
        record_id="IMAGE001",
        prompt="Analyze this architecture diagram and identify security issues",
        system="You are a security architect. Focus on vulnerabilities and compliance gaps.",
        images=[("s3://my-bucket/images/arch.png", "png", "123456789012")],
        videos=None,
        documents=None,
        label_media=True,
        place_media_first=True
    )
    print(image_record)
    print("")
    
    # Example 3: Record with multiple media types
    print("3. Record with multiple media types example:")
    media_record = build_json(
        record_id="MEDIA001",
        prompt="Based on the provided materials, create a comprehensive analysis",
        system="You are a technical analyst. Provide detailed insights and recommendations.",
        images=[("s3://my-bucket/images/dashboard.png", "png", None)],
        videos=[("s3://my-bucket/videos/demo.mp4", "mp4", None)],
        documents=[("s3://my-bucket/docs/manual.pdf", "pdf", "123456789012")],
        label_media=True,
        place_media_first=False  # Media after text
    )
    print(media_record)
    print("")
    
    # Example 4: Batch generation
    print("4. Batch generation example:")
    prompts = [
        "Explain AWS Lambda benefits",
        "Describe VPC components",
        "What are S3 security best practices?",
        "How to configure CloudWatch alarms?",
        "Explain IAM roles and policies"
    ]
    
    batch_records = []
    for i, prompt in enumerate(prompts, start=1):
        record_id = generate_record_id("BATCH", i, 3)
        record = build_json(
            record_id=record_id,
            prompt=prompt,
            system="You are an AWS solutions architect.",
            images=None,
            videos=None,
            documents=None,
            label_media=False,
            place_media_first=True
        )
        batch_records.append(record)
    
    print(f"Generated {len(batch_records)} batch records")
    print("First record:")
    print(batch_records[0])
    print("")
    
    # Save examples to files
    print("5. Saving examples to files...")
    
    # Save single record
    with open("examples/single_example.jsonl", "w") as f:
        f.write(single_record + "\n")
    print("✓ Saved single_example.jsonl")
    
    # Save image record
    with open("examples/image_example.jsonl", "w") as f:
        f.write(image_record + "\n")
    print("✓ Saved image_example.jsonl")
    
    # Save media record
    with open("examples/media_example.jsonl", "w") as f:
        f.write(media_record + "\n")
    print("✓ Saved media_example.jsonl")
    
    # Save batch records
    with open("examples/batch_example.jsonl", "w") as f:
        for record in batch_records:
            f.write(record + "\n")
    print("✓ Saved batch_example.jsonl")
    
    print("")
    print("=== All examples completed successfully ===")
    print("Check the examples/ directory for generated JSONL files")

if __name__ == "__main__":
    main()
