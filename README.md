# NovaBatch

Python CLI that generates JSONL for AWS Bedrock batch jobs and can test Nova prompts directly with Bedrock InvokeModel. It supports Nova models only, including optional vision inputs (images/videos/documents) using S3 locations.

## Install / Run

```bash
# Install dependencies
pip install boto3 botocore

# Run with help
python3 prompt_to_jsonl.py --help
```

Optionally make it executable:
```bash
chmod +x prompt_to_jsonl.py
./prompt_to_jsonl.py --help
```

## Test Nova Prompts with Bedrock (New!)

Test a single prompt directly with Nova models using the `--test` flag:

### Test with Amazon Nova Lite
```bash
python3 prompt_to_jsonl.py \
  --test \
  --model amazon.nova-lite-v1:0 \
  --prompt "Explain what an Amazon VPC is in one sentence." \
  --max-tokens 100 \
  --temperature 0.3
```

### Test with Amazon Nova Pro
```bash
python3 prompt_to_jsonl.py \
  --test \
  --model amazon.nova-pro-v1:0 \
  --prompt "Write a Python function to calculate fibonacci numbers." \
  --system "You are a helpful Python programming assistant." \
  --max-tokens 200 \
  --temperature 0.1
```

### Test with Amazon Nova Micro
```bash
python3 prompt_to_jsonl.py \
  --test \
  --model amazon.nova-micro-v1:0 \
  --prompt "What are the benefits of using AWS Lambda?" \
  --max-tokens 150 \
  --temperature 0.5
```

### Test Mode Parameters
- `--test` Enable test mode (calls Bedrock InvokeModel)
- `--model` Nova model ID (must start with amazon.nova-)
- `--prompt` The prompt to test
- `--system` Optional system prompt
- `--region` AWS region (default: us-east-1)
- `--max-tokens` Maximum tokens to generate (default: 512)
- `--temperature` Generation temperature (default: 0.7)
- `--verbose` Show detailed output including raw response

## Generate JSONL for Nova Batch Processing

### Single Record (Text)
```bash
python3 prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --prompt "Configure a Route 53 zone" \
  --system "You are an expert in AWS infrastructure." \
  --output ../ModelInPut/NovaExample.jsonl
```

### Single Record (Vision via S3)
- Media should precede text (recommended) and you can label them (Image 1:, Video 1:, etc.), following Nova guidance.
```bash
python3 prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --image s3://batch-input-bucket/images/img1.jpg:jpeg:111122223333 \
  --image s3://batch-input-bucket/images/img2.png:png \
  --video s3://batch-input-bucket/videos/clip1.mp4:mp4 \
  --document s3://batch-input-bucket/docs/spec.pdf:pdf \
  --label-media \
  --prompt "Describe Image 2 in detail, then summarize the video." \
  --system "Be concise." \
  --output ./samples/nova_vision_single.jsonl
```

### Batch From File (Vision)
```bash
python3 prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --image s3://batch-inference-input-bucket/images/img1.jpg:jpeg:111122223333 \
  --video s3://batch-inference-input-bucket/videos/video1.mp4:mp4:111122223333 \
  --label-media \
  --prompts-file ./samples/prompts.txt \
  --output ./samples/nova_vision_batch.jsonl
```

### Batch From Stdin (Vision)
```bash
cat ./samples/prompts.txt | python3 prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --image s3://batch-inference-input-bucket/images/img1.jpg:jpeg \
  --from-stdin \
  --output ./samples/nova_vision_batch.jsonl
```

### Record IDs and Appending
```bash
python3 prompt_to_jsonl.py \
  --model amazon.nova-pro-v1:0 \
  --prompts-file ./samples/prompts.txt \
  --record-prefix REC_ --pad-width 4 --start-index 101 \
  --append \
  --output ./samples/nova.jsonl
```

## Supported Models

All modes (test and batch) support **Nova models only**:
- **Amazon Nova Lite**: `amazon.nova-lite-v1:0`
- **Amazon Nova Micro**: `amazon.nova-micro-v1:0`
- **Amazon Nova Pro**: `amazon.nova-pro-v1:0`
- **All Nova models**: Must start with `amazon.nova-`

## Parameters

### Test Mode
- `--test` Enable test mode (calls Bedrock InvokeModel)
- `--model` Nova model ID (must start with amazon.nova-)
- `--prompt` The prompt to test
- `--system` Optional system prompt
- `--region` AWS region (default: us-east-1)
- `--max-tokens` Maximum tokens to generate (default: 512)
- `--temperature` Generation temperature (default: 0.7)
- `--verbose` Show detailed output including raw response

### Batch Mode
- `--model` (required) Nova model ID (must start with `amazon.nova-`)
- `--prompt` Single prompt (single mode)
- `--prompts-file`, `--from-stdin` Batch modes
- `--system` System prompt
- `--output` Output JSONL (stdout if omitted)
- `--image` Repeatable; `s3://bucket/key:format[:bucketOwner]` (e.g., `...:jpeg:111122223333`)
- `--video` Repeatable; `s3://bucket/key:format[:bucketOwner]`
- `--document` Repeatable; `s3://bucket/key:format[:bucketOwner]`
- `--label-media` Insert `Image 1:`, `Video 1:`, etc., before each media item
- `--media-after-text` Place media after the text (default is media first)
- `--record-id` Single mode ID (default RECORD000001)
- `--record-prefix` Batch ID prefix (default RECORD)
- `--pad-width` Batch zero padding (default 6)
- `--start-index` Batch start index (default 1)
- `--append` Append to output if it exists

## Output schema

### Test Mode Response
When using `--test`, the output shows:
```
=== PROMPT TEST SUCCESS ===
Model: amazon.nova-lite-v1:0
Prompt: Explain what an Amazon VPC is in one sentence.
Response: [Model's response here]
```

Use `--verbose` for detailed output including raw response, usage stats, and model ARN.

### Batch Mode (Nova JSONL)
Each line is a JSON object with the following structure. For vision, media items are placed in the `content` array before or after the `text` block, per options.
```json
{
  "recordId": "RECORD000001",
  "modelInput": {
    "system": [{"text": "optional system"}],
    "messages": [
      {
        "role": "user",
        "content": [
          {"text": "Image 1:"},
          {"image": {"format": "jpeg", "source": {"s3Location": {"uri": "s3://.../img1.jpg", "bucketOwner": "111122223333"}}}},
          {"text": "Video 1:"},
          {"video": {"format": "mp4", "source": {"s3Location": {"uri": "s3://.../video1.mp4"}}}},
          {"text": "Your prompt here"}
        ]
      }
    ]
  }
}
```

## Quick Testing

Run the included test script to verify Nova integration:
```bash
python3 test_bedrock.py
```

This will test the tool with different Nova models to ensure everything is working correctly.

## Prerequisites

- AWS credentials configured (via AWS CLI, environment variables, or IAM role)
- Access to Amazon Bedrock with Nova models in your AWS account
- Python 3.7+ with boto3 and botocore

## References
- [Amazon Bedrock InvokeModel API](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-invoke.html)
- Nova vision prompting guidance: [Amazon Nova Vision Understanding Prompting](https://docs.aws.amazon.com/nova/latest/userguide/prompting-vision-prompting.html)
- Batch input format and S3 layout: [Amazon Bedrock Batch Inference Data](https://docs.aws.amazon.com/bedrock/latest/userguide/batch-inference-data.html)
