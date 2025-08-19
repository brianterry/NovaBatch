#!/usr/bin/env python3
import argparse
import json
import sys
import boto3
from typing import List, Optional, Tuple
from botocore.exceptions import ClientError


def validate_nova_model(model_id: str) -> None:
    lower = model_id.lower()
    if not lower.startswith("amazon.nova-"):
        raise ValueError(
            "This tool is Nova-only. Use a model that starts with 'amazon.nova-'."
        )


def format_nova_prompt_for_test(prompt: str, system: Optional[str] = None) -> dict:
    """Format the prompt according to Nova's expected input format for testing"""
    content = [{"text": prompt}]
    
    model_input = {
        "messages": [{"role": "user", "content": content}]
    }
    
    if system:
        model_input["system"] = [{"text": system}]
    
    return model_input


def test_prompt_with_bedrock(model_id: str, prompt: str, system: Optional[str] = None,
                            region: str = "us-east-1", max_tokens: int = 512,
                            temperature: float = 0.7) -> dict:
    """Test a single prompt by calling AWS Bedrock InvokeModel (Nova models only)"""
    
    # Enforce Nova-only for testing
    try:
        validate_nova_model(model_id)
    except ValueError as e:
        return {
            "success": False,
            "model_id": model_id,
            "error_code": "InvalidModel",
            "error_message": str(e)
        }
    
    try:
        # Create Bedrock Runtime client
        client = boto3.client("bedrock-runtime", region_name=region)

        # Format the prompt according to Nova's schema
        request_body = format_nova_prompt_for_test(prompt, system)

        # Convert to JSON
        request = json.dumps(request_body)

        # Invoke the model
        response = client.invoke_model(modelId=model_id, body=request)

        # Parse the response
        response_body = json.loads(response["body"].read())

        # Extract the response text from Nova response format
        response_text = ""
        
        # Nova response structure: output.message.content[].text
        if ("output" in response_body and 
            "message" in response_body["output"] and
            "content" in response_body["output"]["message"] and
            isinstance(response_body["output"]["message"]["content"], list)):
            
            for content_item in response_body["output"]["message"]["content"]:
                if "text" in content_item:
                    response_text += content_item["text"]
        else:
            # Fallback: try to find any text in the response
            response_text = str(response_body)

        return {
            "success": True,
            "model_id": model_id,
            "prompt": prompt,
            "response": response_text,
            "raw_response": response_body,
            "usage": response_body.get("usage", {}),
            "model_arn": response.get("modelArn", "")
        }

    except ClientError as e:
        error_code = e.response["Error"]["Code"]
        error_message = e.response["Error"]["Message"]
        return {
            "success": False,
            "model_id": model_id,
            "error_code": error_code,
            "error_message": error_message
        }
    except Exception as e:
        return {
            "success": False,
            "model_id": model_id,
            "error_code": "UnknownError",
            "error_message": str(e)
        }


def generate_record_id(prefix: str, index: int, pad_width: int) -> str:
    num = str(index)
    if pad_width > 0 and len(num) < pad_width:
        num = ("0" * (pad_width - len(num))) + num
    return f"{prefix}{num}"


def marshal_nova(record_id: str, prompt: str, system: Optional[str]) -> dict:
    model_input = {
        "messages": [
            {
                "role": "user",
                "content": [{"text": prompt}],
            }
        ]
    }
    if system:
        model_input["system"] = [{"text": system}]
    return {"recordId": record_id, "modelInput": model_input}


def build_json(record_id: str, prompt: str, system: Optional[str], *,
               images: Optional[List[Tuple[str, str, Optional[str]]]] = None,
               videos: Optional[List[Tuple[str, str, Optional[str]]]] = None,
               documents: Optional[List[Tuple[str, str, Optional[str]]]] = None,
               label_media: bool = False,
               place_media_first: bool = True) -> str:
    # Build Nova content array
    content: List[dict] = []

    def add_label(kind: str, index: int) -> None:
        if label_media:
            content.append({"text": f"{kind} {index}:"})

    def add_s3_block(kind: str, uri: str, fmt: str, owner: Optional[str]) -> None:
        entry = {
            kind: {
                "format": fmt,
                "source": {
                    "s3Location": {
                        "uri": uri
                    }
                }
            }
        }
        if owner:
            entry[kind]["source"]["s3Location"]["bucketOwner"] = owner
        content.append(entry)

    if place_media_first:
        if images:
            for i, (uri, fmt, owner) in enumerate(images, start=1):
                add_label("Image", i)
                add_s3_block("image", uri, fmt, owner)
        if videos:
            for i, (uri, fmt, owner) in enumerate(videos, start=1):
                add_label("Video", i)
                add_s3_block("video", uri, fmt, owner)
        if documents:
            for i, (uri, fmt, owner) in enumerate(documents, start=1):
                add_label("Document", i)
                add_s3_block("document", uri, fmt, owner)
        content.append({"text": prompt})
    else:
        content.append({"text": prompt})
        if images:
            for i, (uri, fmt, owner) in enumerate(images, start=1):
                add_label("Image", i)
                add_s3_block("image", uri, fmt, owner)
        if videos:
            for i, (uri, fmt, owner) in enumerate(videos, start=1):
                add_label("Video", i)
                add_s3_block("video", uri, fmt, owner)
        if documents:
            for i, (uri, fmt, owner) in enumerate(documents, start=1):
                add_label("Document", i)
                add_s3_block("document", uri, fmt, owner)

    model_input = {"messages": [{"role": "user", "content": content}]}
    if system:
        model_input["system"] = [{"text": system}]
    obj = {"recordId": record_id, "modelInput": model_input}
    return json.dumps(obj, ensure_ascii=False)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="NovaBatch: Create JSONL for AWS Nova batch from prompt(s) or test Nova prompts with Bedrock")
    p.add_argument("--model", required=True, help="Nova model ID (must start with amazon.nova-)")
    p.add_argument("--prompt", default="", help="Single prompt (use batch flags for multiple)")
    p.add_argument("--system", default="", help="Optional system prompt")
    p.add_argument("--output", default="", help="Output JSONL file path (stdout if empty)")
    p.add_argument("--prompts-file", default="", help="Text file with one prompt per line (batch mode)")
    p.add_argument("--from-stdin", action="store_true", help="Read prompts (one per line) from stdin (batch mode)")

    # Test mode arguments
    p.add_argument("--test", action="store_true", help="Test the prompt by calling Bedrock InvokeModel")
    p.add_argument("--region", default="us-east-1", help="AWS region for Bedrock (default: us-east-1)")
    p.add_argument("--max-tokens", type=int, default=512, help="Maximum tokens to generate (default: 512)")
    p.add_argument("--temperature", type=float, default=0.7, help="Temperature for generation (default: 0.7)")
    p.add_argument("--verbose", action="store_true", help="Show verbose output including raw response")

    # Vision media descriptors: s3://uri:format[:bucketOwner], can be repeated
    p.add_argument("--image", action="append", default=None,
                   help="Image descriptor: s3://bucket/key:format[:bucketOwner]. Repeat for multiple images.")
    p.add_argument("--video", action="append", default=None,
                   help="Video descriptor: s3://bucket/key:format[:bucketOwner]. Repeat for multiple videos.")
    p.add_argument("--document", action="append", default=None,
                   help="Document descriptor: s3://bucket/key:format[:bucketOwner]. Repeat for multiple documents.")
    p.add_argument("--label-media", action="store_true",
                   help="Insert label text blocks like 'Image 1:' before each media item.")
    p.add_argument("--media-after-text", action="store_true",
                   help="Place media after text instead of before (default places media first).")

    # IDs
    p.add_argument("--record-id", default="RECORD000001", help="Single mode record ID")
    p.add_argument("--start-index", type=int, default=1, help="Batch starting index")
    p.add_argument("--pad-width", type=int, default=6, help="Batch zero-pad width")
    p.add_argument("--record-prefix", default="RECORD", help="Batch record ID prefix")
    p.add_argument("--append", action="store_true", help="Append to output (batch mode)")
    return p.parse_args()


def main() -> None:
    args = parse_args()

    # Always enforce Nova-only
    try:
        validate_nova_model(args.model)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)

    # Check if we're in test mode
    if args.test:
        if not args.prompt:
            print("Error: --prompt is required when using --test mode.", file=sys.stderr)
            sys.exit(1)
        
        # Test the prompt with Bedrock
        result = test_prompt_with_bedrock(
            model_id=args.model,
            prompt=args.prompt,
            system=args.system or None,
            region=args.region,
            max_tokens=args.max_tokens,
            temperature=args.temperature
        )
        
        if result["success"]:
            print("=== PROMPT TEST SUCCESS ===")
            print(f"Model: {result['model_id']}")
            print(f"Prompt: {result['prompt']}")
            if args.system:
                print(f"System: {args.system}")
            print(f"Response: {result['response']}")
            
            if args.verbose:
                print(f"\n=== VERBOSE OUTPUT ===")
                print(f"Raw Response: {json.dumps(result['raw_response'], indent=2)}")
                if result.get('usage'):
                    print(f"Usage: {json.dumps(result['usage'], indent=2)}")
                if result.get('model_arn'):
                    print(f"Model ARN: {result['model_arn']}")
        else:
            print("=== PROMPT TEST FAILED ===")
            print(f"Model: {result['model_id']}")
            print(f"Error Code: {result['error_code']}")
            print(f"Error Message: {result['error_message']}")
            sys.exit(1)
        
        return

    is_batch = bool(args.prompts_file) or bool(args.from_stdin)

    def parse_descriptors(values: Optional[List[str]]) -> List[Tuple[str, str, Optional[str]]]:
        parsed: List[Tuple[str, str, Optional[str]]] = []
        if not values:
            return parsed
        for v in values:
            parts = v.rsplit(":", 2)
            if len(parts) < 2:
                print(f"Invalid media descriptor '{v}'. Expected 's3://...:format[:bucketOwner]'.", file=sys.stderr)
                sys.exit(1)
            if len(parts) == 2:
                uri, fmt = parts
                owner = None
            else:
                uri, fmt, owner = parts
            parsed.append((uri, fmt, owner))
        return parsed

    images = parse_descriptors(args.image)
    videos = parse_descriptors(args.video)
    documents = parse_descriptors(args.document)
    label_media = bool(args.label_media)
    place_media_first = not bool(args.media_after_text)

    if not is_batch:
        if not args.prompt:
            print("Error: --prompt is required for single mode. For batch use --prompts-file or --from-stdin.", file=sys.stderr)
            sys.exit(1)
        line = build_json(
            args.record_id,
            args.prompt,
            args.system or None,
            images=images,
            videos=videos,
            documents=documents,
            label_media=label_media,
            place_media_first=place_media_first,
        )
        if not args.output:
            print(line)
            return
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        print(f"Wrote 1 record to {args.output} in Nova format")
        return

    # Batch mode
    if args.prompts_file:
        reader = open(args.prompts_file, "r", encoding="utf-8")
        close_reader = True
    else:
        reader = sys.stdin
        close_reader = False

    try:
        if args.output:
            mode = "a" if args.append else "w"
            out = open(args.output, mode, encoding="utf-8")
            close_out = True
        else:
            out = sys.stdout
            close_out = False

        count = 0
        index = args.start_index
        for raw in reader:
            prompt_line = raw.strip()
            if not prompt_line:
                continue
            rec_id = generate_record_id(args.record_prefix, index, args.pad_width)
            line = build_json(
                rec_id,
                prompt_line,
                args.system or None,
                images=images,
                videos=videos,
                documents=documents,
                label_media=label_media,
                place_media_first=place_media_first,
            )
            out.write(line + "\n")
            index += 1
            count += 1
        if args.output:
            print(f"Wrote {count} records to {args.output} in Nova format", file=sys.stderr)
    finally:
        if close_reader:
            reader.close()
        if 'close_out' in locals() and close_out:
            out.close()


if __name__ == "__main__":
    main()


