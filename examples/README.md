# Examples Directory

This directory contains practical examples demonstrating how to use the NovaBatch tool for both testing Nova models and generating JSONL files for batch processing.

## File Structure

```
examples/
├── README.md                    # This file
├── test_nova_models.sh         # Shell script examples for testing Nova models
├── generate_jsonl_examples.sh  # Shell script examples for JSONL generation
├── batch_prompts.txt           # Sample prompts file for batch processing
└── python_examples.py          # Python programmatic examples
```

## Quick Start

### 1. Testing Nova Models

Test single prompts with Nova models using the `--test` flag:

```bash
# Make scripts executable
chmod +x examples/*.sh

# Run Nova model testing examples
./examples/test_nova_models.sh
```

**Prerequisites:**
- AWS credentials configured
- Access to Nova models in your AWS account
- Python 3.7+ with boto3 and botocore installed

### 2. Generating JSONL Files

Generate JSONL files for batch processing:

```bash
# Run JSONL generation examples
./examples/generate_jsonl_examples.sh
```

**Prerequisites:**
- Python 3.7+
- No AWS credentials required (offline JSONL generation)

### 3. Python Programmatic Usage

Use the module programmatically in your Python code:

```bash
# Run Python examples
python3 examples/python_examples.py
```

## Example Categories

### Shell Script Examples

#### `test_nova_models.sh`
Demonstrates testing different Nova models:
- **Nova Lite**: Basic prompt testing
- **Nova Pro**: System prompt testing
- **Nova Micro**: Creative prompt testing
- **Verbose output**: Detailed response information

#### `generate_jsonl_examples.sh`
Shows various JSONL generation scenarios:
- Single record with system prompt
- Batch processing from prompts file
- Vision-enabled JSONL with images
- Document analysis JSONL
- Complex multi-media JSONL

### Python Examples

#### `python_examples.py`
Programmatic usage examples:
- Testing Nova models via API
- Generating JSONL records programmatically
- Custom record ID formatting
- Batch processing with custom logic
- Prompt formatting utilities

## Sample Prompts

The `batch_prompts.txt` file contains 10 AWS-related prompts suitable for batch processing:
- AWS Lambda benefits
- VPC components
- S3 security best practices
- CloudWatch alarms
- IAM concepts
- RDS backup strategies
- Load balancer architecture
- API Gateway security
- CloudFormation benefits
- S3 versioning and lifecycle

## Customization

### Modifying Prompts
Edit `batch_prompts.txt` to add your own prompts, one per line.

### Adjusting Parameters
Modify the shell scripts to change:
- Model IDs (ensure they start with `amazon.nova-`)
- Temperature and max-tokens values
- System prompts
- Media file paths

### Extending Python Examples
The Python examples show how to:
- Import and use the module functions
- Handle errors gracefully
- Create custom record ID formats
- Implement conditional logic for system prompts

## Output Files

Running the examples will create several JSONL files:
- `single_record.jsonl` - Single prompt example
- `batch_records.jsonl` - Batch processing example
- `vision_analysis.jsonl` - Image analysis example
- `document_analysis.jsonl` - Document processing example
- `complex_analysis.jsonl` - Multi-media analysis example
- `programmatic_output.jsonl` - Python-generated records
- `batch_security.jsonl` - Security-focused batch records

## Troubleshooting

### Common Issues

1. **Permission Denied**: Make scripts executable with `chmod +x examples/*.sh`

2. **AWS Credentials**: Ensure you have valid AWS credentials for Nova testing

3. **Model Access**: Verify you have access to Nova models in your AWS region

4. **Python Path**: Ensure the parent directory is in your Python path for imports

### Testing Without AWS

To test JSONL generation without AWS credentials:
```bash
# Skip Nova testing, only generate JSONL files
./examples/generate_jsonl_examples.sh
python3 examples/python_examples.py
```

## Next Steps

After running the examples:
1. Review the generated JSONL files
2. Modify prompts and parameters for your use case
3. Integrate the Python functions into your applications
4. Use the generated JSONL files with AWS Bedrock batch processing

## Support

For issues or questions:
- Check the main README.md for detailed usage information
- Review the help output: `python3 prompt_to_jsonl.py --help`
- Ensure all prerequisites are met
- Verify AWS credentials and model access
