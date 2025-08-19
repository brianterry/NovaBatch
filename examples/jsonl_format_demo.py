#!/usr/bin/env python3
"""
NovaBatch: Standalone demonstration of JSONL format for Nova models
This script shows the expected output format without requiring external dependencies
"""

import json

def create_nova_jsonl_record(record_id, prompt, system=None, images=None, videos=None, documents=None, label_media=False, place_media_first=True):
    """Create a Nova-formatted JSONL record"""
    
    # Build content array
    content = []
    
    if place_media_first:
        # Add media first, then text
        if images:
            for i, (uri, fmt, owner) in enumerate(images, start=1):
                if label_media:
                    content.append({"text": f"Image {i}:"})
                content.append({
                    "image": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
        
        if videos:
            for i, (uri, fmt, owner) in enumerate(videos, start=1):
                if label_media:
                    content.append({"text": f"Video {i}:"})
                content.append({
                    "video": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
        
        if documents:
            for i, (uri, fmt, owner) in enumerate(documents, start=1):
                if label_media:
                    content.append({"text": f"Document {i}:"})
                content.append({
                    "document": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
        
        # Add text prompt
        content.append({"text": prompt})
    
    else:
        # Add text first, then media
        content.append({"text": prompt})
        
        if images:
            for i, (uri, fmt, owner) in enumerate(images, start=1):
                if label_media:
                    content.append({"text": f"Image {i}:"})
                content.append({
                    "image": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
        
        if videos:
            for i, (uri, fmt, owner) in enumerate(videos, start=1):
                if label_media:
                    content.append({"text": f"Video {i}:"})
                content.append({
                    "video": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
        
        if documents:
            for i, (uri, fmt, owner) in enumerate(documents, start=1):
                if label_media:
                    content.append({"text": f"Document {i}:"})
                content.append({
                    "document": {
                        "format": fmt,
                        "source": {
                            "s3Location": {
                                "uri": uri,
                                **({"bucketOwner": owner} if owner else {})
                            }
                        }
                    }
                })
    
    # Build the record
    record = {
        "recordId": record_id,
        "modelInput": {
            "messages": [
                {
                    "role": "user",
                    "content": content
                }
            ]
        }
    }
    
    # Add system prompt if provided
    if system:
        record["modelInput"]["system"] = [{"text": system}]
    
    return json.dumps(record, ensure_ascii=False)

def main():
    """Demonstrate various JSONL formats"""
    print("=== Nova JSONL Format Demonstration ===")
    print("This script shows the expected output format for Nova batch processing")
    print("")
    
    # Example 1: Simple text prompt
    print("1. Simple text prompt:")
    simple_record = create_nova_jsonl_record(
        record_id="SIMPLE001",
        prompt="What is Amazon S3?",
        system="You are an AWS expert. Provide a clear, concise explanation."
    )
    print(simple_record)
    print("")
    
    # Example 2: Text prompt with image
    print("2. Text prompt with image:")
    image_record = create_nova_jsonl_record(
        record_id="IMAGE001",
        prompt="Analyze this architecture diagram and identify security issues",
        system="You are a security architect. Focus on vulnerabilities and compliance gaps.",
        images=[("s3://my-bucket/images/arch.png", "png", "123456789012")],
        label_media=True
    )
    print(image_record)
    print("")
    
    # Example 3: Complex multi-media prompt
    print("3. Complex multi-media prompt:")
    media_record = create_nova_jsonl_record(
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
    
    # Example 4: Batch processing format
    print("4. Batch processing format:")
    batch_prompts = [
        "Explain AWS Lambda benefits",
        "Describe VPC components", 
        "What are S3 security best practices?",
        "How to configure CloudWatch alarms?",
        "Explain IAM roles and policies"
    ]
    
    batch_records = []
    for i, prompt in enumerate(batch_prompts, start=1):
        record_id = f"BATCH{i:03d}"
        record = create_nova_jsonl_record(
            record_id=record_id,
            prompt=prompt,
            system="You are an AWS solutions architect."
        )
        batch_records.append(record)
    
    print(f"Generated {len(batch_records)} batch records")
    print("First record:")
    print(batch_records[0])
    print("")
    
    # Example 5: Vision analysis with multiple images
    print("5. Vision analysis with multiple images:")
    vision_record = create_nova_jsonl_record(
        record_id="VISION001",
        prompt="Compare these two network diagrams and identify the differences",
        system="You are a network architect. Focus on topology changes and configuration differences.",
        images=[
            ("s3://my-bucket/images/network-before.png", "png", None),
            ("s3://my-bucket/images/network-after.png", "png", None)
        ],
        label_media=True
    )
    print(vision_record)
    print("")
    
    # Save examples to files
    print("6. Saving examples to files...")
    
    # Save individual examples
    with open("examples/simple_demo.jsonl", "w") as f:
        f.write(simple_record + "\n")
    print("✓ Saved simple_demo.jsonl")
    
    with open("examples/image_demo.jsonl", "w") as f:
        f.write(image_record + "\n")
    print("✓ Saved image_demo.jsonl")
    
    with open("examples/media_demo.jsonl", "w") as f:
        f.write(media_record + "\n")
    print("✓ Saved media_demo.jsonl")
    
    with open("examples/vision_demo.jsonl", "w") as f:
        f.write(vision_record + "\n")
    print("✓ Saved vision_demo.jsonl")
    
    # Save batch example
    with open("examples/batch_demo.jsonl", "w") as f:
        for record in batch_records:
            f.write(record + "\n")
    print("✓ Saved batch_demo.jsonl")
    
    print("")
    print("=== All examples completed successfully ===")
    print("Check the examples/ directory for generated JSONL files")
    print("")
    print("These files can be used with AWS Bedrock batch processing for Nova models")

if __name__ == "__main__":
    main()
