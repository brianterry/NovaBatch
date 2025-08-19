#!/bin/bash
# Examples of testing Nova models with NovaBatch --test flag

echo "=== Testing Nova Models with Bedrock ==="
echo "Make sure you have AWS credentials configured!"
echo ""

# Test 1: Basic prompt with Nova Lite
echo "1. Testing basic prompt with Nova Lite..."
python3 ../prompt_to_jsonl.py \
  --test \
  --model amazon.nova-lite-v1:0 \
  --prompt "What is Amazon S3?" \
  --max-tokens 100 \
  --temperature 0.3

echo ""
echo "---"
echo ""

# Test 2: System prompt with Nova Pro
echo "2. Testing system prompt with Nova Pro..."
python3 ../prompt_to_jsonl.py \
  --test \
  --model amazon.nova-pro-v1:0 \
  --prompt "Write a CloudFormation template for an S3 bucket" \
  --system "You are an AWS CloudFormation expert. Provide complete, working templates." \
  --max-tokens 200 \
  --temperature 0.1

echo ""
echo "---"
echo ""

# Test 3: Creative prompt with Nova Micro
echo "3. Testing creative prompt with Nova Micro..."
python3 ../prompt_to_jsonl.py \
  --test \
  --model amazon.nova-micro-v1:0 \
  --prompt "Explain serverless architecture using a cooking analogy" \
  --max-tokens 150 \
  --temperature 0.8

echo ""
echo "---"
echo ""

# Test 4: Verbose output example
echo "4. Testing verbose output with Nova Lite..."
python3 ../prompt_to_jsonl.py \
  --test \
  --model amazon.nova-lite-v1:0 \
  --prompt "What are the main AWS regions?" \
  --max-tokens 80 \
  --temperature 0.2 \
  --verbose

echo ""
echo "=== All tests completed ==="
