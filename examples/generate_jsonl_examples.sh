#!/bin/bash
# Examples of generating JSONL files for Nova batch processing with NovaBatch

echo "=== Generating JSONL Files for Nova Batch Processing ==="
echo ""

# Example 1: Single record with system prompt
echo "1. Generating single record JSONL..."
python3 ../prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --prompt "Explain the difference between Security Groups and Network ACLs" \
  --system "You are an AWS networking expert. Provide clear, practical examples." \
  --output single_record.jsonl

echo "✓ Created single_record.jsonl"
echo ""

# Example 2: Batch from prompts file
echo "2. Generating batch JSONL from prompts file..."
python3 ../prompt_to_jsonl.py \
  --model amazon.nova-lite-v1:0 \
  --prompts-file batch_prompts.txt \
  --record-prefix "BATCH" \
  --pad-width 4 \
  --start-index 1 \
  --output batch_records.jsonl

echo "✓ Created batch_records.jsonl"
echo ""

# Example 3: Vision-enabled JSONL with images
echo "3. Generating vision-enabled JSONL..."
python3 ../prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --image "s3://my-bucket/images/architecture.png:png:123456789012" \
  --image "s3://my-bucket/images/network-diagram.jpg:jpeg" \
  --label-media \
  --prompt "Analyze these architecture diagrams and identify potential security issues" \
  --system "You are a security architect. Focus on identifying vulnerabilities and compliance gaps." \
  --output vision_analysis.jsonl

echo "✓ Created vision_analysis.jsonl"
echo ""

# Example 4: Document analysis JSONL
echo "4. Generating document analysis JSONL..."
python3 ../prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --document "s3://my-bucket/docs/security-policy.pdf:pdf:123456789012" \
  --prompt "Summarize the key security requirements from this document" \
  --system "You are a compliance expert. Extract and organize requirements clearly." \
  --output document_analysis.jsonl

echo "✓ Created document_analysis.jsonl"
echo ""

# Example 5: Complex multi-media JSONL
echo "5. Generating complex multi-media JSONL..."
python3 ../prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --image "s3://my-bucket/images/dashboard.png:png" \
  --video "s3://my-bucket/videos/demo.mp4:mp4" \
  --document "s3://my-bucket/docs/user-manual.pdf:pdf" \
  --label-media \
  --media-after-text \
  --prompt "Based on the dashboard image, video demo, and user manual, provide a comprehensive analysis of the system's user experience and suggest improvements" \
  --system "You are a UX designer and product analyst. Focus on user experience, accessibility, and workflow efficiency." \
  --output complex_analysis.jsonl

echo "✓ Created complex_analysis.jsonl"
echo ""

echo "=== All JSONL files generated successfully ==="
echo "Files created in examples/ directory:"
ls -la examples/*.jsonl
