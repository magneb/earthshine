# Cloudflare R2 Implementation Details

You asked about **Cloudflare R2** for hosting your data. This is a robust option that keeps your git repository clean and offers excellent performance.

## Answers to Your Questions

### 1. Can anyone access the data?
**Yes.**
*   **Public Access:** You can enable "Public Access" on your R2 bucket. This gives you a URL like `https://pub-xxxxxxxx.r2.dev/data.json`.
*   **Custom Domain (Better):** You can connect a domain (e.g., `data.earthshine.org`) to the bucket. This puts Cloudflare's CDN in front of it.
*   **CORS:** You will need to configure CORS (Cross-Origin Resource Sharing) on the bucket to allow your GitHub Pages site (`https://yourname.github.io`) to fetch the JSON file.

### 2. Do I use a token to write?
**Yes.**
*   R2 uses the **S3 API** standard.
*   You will generate an **API Token** in the Cloudflare Dashboard with **Edit** permissions.
*   This gives you an `Access Key ID` and `Secret Access Key`.
*   You provide these to your Python script (via environment variables) to upload the file.

### 3. Are loading times reasonable?
**Yes, extremely fast.**
*   **CDN Integration:** R2 is natively integrated with Cloudflare's global Content Delivery Network (CDN).
*   **Caching:** When a user requests `data.json`, Cloudflare caches it at a data center near them. Subsequent users get the cached copy instantly.
*   **Performance:** For a 5MB file, this is significantly faster than a raw GitHub raw URL in many regions, though GitHub is also quite fast.

---

## Implementation Plan

### 1. Prerequisites
You need to add `boto3` (the AWS SDK for Python, which works with R2) to your project.

```bash
# Add to pyproject.toml or requirements.txt
boto3>=1.34.0
```

### 2. The Upload Script (`upload_to_r2.py`)

Here is the script you would run in your pipeline after generating the data.

```python
import boto3
import os
from botocore.exceptions import NoCredentialsError

# Configuration
ACCOUNT_ID = os.getenv('R2_ACCOUNT_ID')
ACCESS_KEY = os.getenv('R2_ACCESS_KEY_ID')
SECRET_KEY = os.getenv('R2_SECRET_ACCESS_KEY')
BUCKET_NAME = 'earthshine-data'
FILE_PATH = 'docs/data.json'
OBJECT_NAME = 'data.json'

def upload_to_r2():
    print(f"Uploading {FILE_PATH} to R2...")
    
    s3_client = boto3.client(
        service_name='s3',
        endpoint_url=f'https://{ACCOUNT_ID}.r2.cloudflarestorage.com',
        aws_access_key_id=ACCESS_KEY,
        aws_secret_access_key=SECRET_KEY,
        region_name='auto', # R2 doesn't use regions, but boto3 requires this
    )

    try:
        s3_client.upload_file(
            FILE_PATH, 
            BUCKET_NAME, 
            OBJECT_NAME,
            ExtraArgs={
                'ContentType': 'application/json',
                'CacheControl': 'max-age=3600' # Cache for 1 hour
            }
        )
        print("Upload Successful")
    except NoCredentialsError:
        print("Credentials not available")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    upload_to_r2()
```

### 3. CORS Configuration
To allow your GitHub Pages site to read this data, you must set a CORS policy on the bucket. You can do this via the `boto3` script or the Cloudflare Dashboard.

**JSON Policy:**
```json
[
    {
        "AllowedOrigins": ["https://<your-username>.github.io"],
        "AllowedMethods": ["GET", "HEAD"],
        "AllowedHeaders": ["*"],
        "ExposeHeaders": ["ETag"],
        "MaxAgeSeconds": 3000
    }
]
```

## Verdict
*   **Complexity:** Medium (Requires Cloudflare account + API keys + Boto3).
*   **Scalability:** High (Can grow to TBs of data).
*   **Cost:** Free (R2 has 10GB free storage, free egress).

**Recommendation:** If you want to distribute the data widely and ensure top-tier performance without bloating your git repo, **this is the best choice.**
