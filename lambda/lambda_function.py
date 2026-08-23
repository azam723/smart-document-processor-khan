import boto3
import urllib.parse
import json

s3 = boto3.client("s3")

OUTPUT_BUCKET = "smart-document-processor-khan-output"


def lambda_handler(event, context):

    print("=== Smart Document Processor v7 Started ===")

    for record in event["Records"]:

        # Get input bucket
        input_bucket = record["s3"]["bucket"]["name"]

        # Get uploaded file name
        input_file = record["s3"]["object"]["key"]

        # Decode URL-encoded file name
        input_file = urllib.parse.unquote_plus(input_file)

        # Remove incoming/ from the path
        file_name = input_file.replace("incoming/", "", 1)

        print(f"Input Bucket: {input_bucket}")
        print(f"Input File: {input_file}")

        try:

            # Download document
            print("Downloading document from S3...")

            response = s3.get_object(
                Bucket=input_bucket,
                Key=input_file
            )

            # Get file metadata
            file_size = response["ContentLength"]
            content_type = response["ContentType"]

            print(f"File Size: {file_size} bytes")
            print(f"Content Type: {content_type}")

            # Read document
            document_content = response["Body"].read().decode("utf-8")

            print("Document successfully read.")

            # Process document
            processed_content = document_content.upper()

            print("Document processing completed.")

            # Create processed file path
            output_file = f"processed/{file_name}"

            # Save processed document
            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=output_file,
                Body=processed_content
            )

            print(f"Output file created: {output_file}")

            # Create success metadata
            metadata = {
                "file_name": file_name,
                "file_size": file_size,
                "content_type": content_type,
                "status": "PROCESSED"
            }

            # Create metadata file name
            metadata_file = (
                f"processed/{file_name.rsplit('.', 1)[0]}.json"
            )

            # Save success metadata
            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=metadata_file,
                Body=json.dumps(metadata, indent=4),
                ContentType="application/json"
            )

            print(f"Metadata file created: {metadata_file}")

        except Exception as error:

            print("=== DOCUMENT PROCESSING FAILED ===")
            print(f"Error Type: {type(error).__name__}")
            print(f"Error Message: {str(error)}")

            # Create failure metadata
            failure_metadata = {
                "file_name": file_name,
                "status": "FAILED",
                "error_type": type(error).__name__,
                "error_message": str(error)
            }

            # Create failed metadata file path
            failure_metadata_file = (
                f"failed/{file_name.rsplit('.', 1)[0]}.json"
            )

            # Save failed document metadata
            s3.put_object(
                Bucket=OUTPUT_BUCKET,
                Key=failure_metadata_file,
                Body=json.dumps(failure_metadata, indent=4),
                ContentType="application/json"
            )

            print(
                f"Failure metadata created: {failure_metadata_file}"
            )

            # Re-raise the error so Lambda is marked as failed
            raise error

    print("=== Smart Document Processor Completed Successfully ===")

    return {
        "statusCode": 200,
        "message": "Document processed successfully"
    }