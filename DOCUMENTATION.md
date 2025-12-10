# itsLib - Plagiarism Detection System Library

**itsLib** is a Python client library for the Plagiarism Detection System API. It provides a simple and intuitive interface for text plagiarism checking, bulk text management, and visualization of similarity results.

## Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Client API](#client-api)
- [Admin API](#admin-api)
- [Visualization](#visualization)
- [Error Handling](#error-handling)
- [Advanced Features](#advanced-features)
- [Examples](#examples)

---

## Installation

### Basic Installation

```bash
pip install -e .
```

### With Visualization Support

If you want to use the visualization features (heatmaps, charts), install with the `viz` extras:

```bash
pip install -e .[viz]
```

Or install all optional dependencies:

```bash
pip install -e .[all]
```

### Manual Dependencies

If you prefer to install dependencies manually:

```bash
# Core dependencies
pip install requests urllib3

# Visualization dependencies (optional)
pip install matplotlib numpy
```

---

## Quick Start

### Client Operations

```python
from itsLib import ITSClient

# Initialize client
client = ITSClient("https://your-server.com")

# Check a text for plagiarism
result = client.check_text(
    content="This is the text content to check for plagiarism.",
    title="My Document",
    author="John Doe"
)

print(f"Text ID: {result['text-id']}")
print(f"Similarity: {result['most-similar-percent'] * 100:.1f}%")
```

### Admin Operations

```python
from itsLib import ITSAdmin

# Initialize admin
admin = ITSAdmin("https://your-server.com")

# Upload multiple texts at once
texts = [
    {
        "content": "First document content...",
        "title": "Document 1",
        "author": "Author 1"
    },
    {
        "content": "Second document content...",
        "title": "Document 2",
        "author": "Author 2"
    }
]

result = admin.bulk_upload(texts)
print(f"Uploaded {len(result)} texts")
```

---

## Client API

The `ITSClient` class provides methods for individual text operations.

### Initialization

```python
from itsLib import ITSClient

client = ITSClient(
    base_url="https://your-server.com",
    timeout=300  # Request timeout in seconds (default: 300)
)
```

**Parameters:**
- `base_url` (str): The API server URL
- `timeout` (int, optional): Request timeout in seconds. Default: 300

### Methods

#### `check_text(content, title, author)`

Submit a text for plagiarism checking.

```python
result = client.check_text(
    content="The text content to analyze...",
    title="Document Title",
    author="Author Name"
)
```

**Parameters:**
- `content` (str): The text content to check
- `title` (str): Document title
- `author` (str): Author name

**Returns:** Dictionary containing:
- `text-id` (int): Assigned text ID
- `date` (str): Submission date
- `text-content` (str): The submitted text
- `number-of-sentence` (int): Number of sentences
- `similar-texts-ids` (str): IDs of similar texts
- `most-similar-percent` (float): Highest similarity percentage (0.0-1.0)
- `sentence-matches` (list): Detailed sentence-level matches

**Example:**
```python
result = client.check_text(
    content="Python is a powerful programming language. It is widely used in data science.",
    title="Python Programming",
    author="Jane Smith"
)

print(f"Text ID: {result['text-id']}")
print(f"Sentences: {result['number-of-sentence']}")
print(f"Max Similarity: {result['most-similar-percent'] * 100:.1f}%")
```

#### `get_status()`

Get the server status.

```python
status = client.get_status()
```

**Returns:** Dictionary containing:
- `server-status` (str): Server status ("on" or "off")
- `db-status` (str): Database status
- `num-of-texts` (int): Total number of texts in the system
- `num-of-vectors` (int): Total number of vectors

**Example:**
```python
status = client.get_status()
print(f"Server: {status['server-status']}")
print(f"Total texts: {status['num-of-texts']}")
```

#### `get_heatmap(text_id)`

Get a similarity heatmap for a specific text.

```python
heatmap = client.get_heatmap(text_id=42)
```

**Parameters:**
- `text_id` (int): The text ID to get heatmap for

**Returns:** Dictionary containing:
- `text-id` (int): The queried text ID
- `most-similar-text-id` (int): ID of the most similar text
- `heatmap` (list): 2D similarity matrix
- `own-sentences` (list): Sentences from the queried text
- `most-similar-sentences` (list): Sentences from the most similar text

**Example:**
```python
heatmap = client.get_heatmap(42)
print(f"Most similar text: {heatmap['most-similar-text-id']}")
print(f"Heatmap dimensions: {len(heatmap['heatmap'])} x {len(heatmap['heatmap'][0])}")
```

#### `delete_text(text_id)`

Delete a text from the system.

```python
result = client.delete_text(text_id=42)
```

**Parameters:**
- `text_id` (int): The text ID to delete

**Returns:** Dictionary with deletion confirmation

**Example:**
```python
result = client.delete_text(42)
print(f"Deleted text ID: {result.get('text-id')}")
```

---

## Admin API

The `ITSAdmin` class provides bulk operations and system management.

### Initialization

```python
from itsLib import ITSAdmin

admin = ITSAdmin(
    base_url="https://your-server.com",
    timeout=300,      # Request timeout in seconds (default: 300)
    batch_size=50     # Batch size for bulk operations (default: 50)
)
```

**Parameters:**
- `base_url` (str): The API server URL
- `timeout` (int, optional): Request timeout in seconds. Default: 300
- `batch_size` (int, optional): Number of items per batch in bulk operations. Default: 50

### Methods

#### `bulk_upload(texts)`

Upload multiple texts at once. Automatically splits into batches if needed.

```python
texts = [
    {
        "content": "Text content 1...",
        "title": "Document 1",
        "author": "Author 1"
    },
    {
        "content": "Text content 2...",
        "title": "Document 2",
        "author": "Author 2"
    }
]

result = admin.bulk_upload(texts)
```

**Parameters:**
- `texts` (list): List of dictionaries, each containing:
  - `content` (str): Text content
  - `title` (str): Document title
  - `author` (str): Author name

**Returns:** List of dictionaries, one per uploaded text:
- `text-id` or `textid` (int): Assigned text ID
- `date` (str): Upload date
- `status` (str): Upload status
- Other fields similar to `check_text()`

**Automatic Batching:**
- If `len(texts) > batch_size`, the library automatically splits the upload into multiple batches
- Adds 1-second delay between batches to avoid overwhelming the server
- Returns combined results from all batches

**Example:**
```python
# Upload 150 texts with batch_size=50 (will create 3 batches)
admin = ITSAdmin("https://server.com", batch_size=50)

texts = []
for i in range(150):
    texts.append({
        "content": f"Document content {i}...",
        "title": f"Document {i}",
        "author": f"Author {i}"
    })

result = admin.bulk_upload(texts)
print(f"Uploaded {len(result)} texts in {(len(texts) + 49) // 50} batches")
```

#### `bulk_delete(text_ids)`

Delete multiple texts at once. Automatically splits into batches if needed.

```python
text_ids = [1, 2, 3, 4, 5]
result = admin.bulk_delete(text_ids)
```

**Parameters:**
- `text_ids` (list): List of text IDs to delete

**Returns:** List of dictionaries, one per deletion:
- `text-id` (int): The deleted text ID
- `status` (str): "succesfull" or "fail"
- `deleted-vectors` (int): Number of vectors deleted
- `deleted-connection` (int): Number of connections deleted
- `error` (str, optional): Error message if failed

**Automatic Batching:**
- If `len(text_ids) > batch_size`, the library automatically splits into batches
- Adds 1-second delay between batches
- Returns combined results from all batches

**Example:**
```python
# Delete 100 texts with batch_size=30 (will create 4 batches)
admin = ITSAdmin("https://server.com", batch_size=30)

text_ids = list(range(1, 101))
result = admin.bulk_delete(text_ids)

successful = sum(1 for r in result if r['status'] == 'succesfull')
print(f"Successfully deleted {successful}/{len(text_ids)} texts")
```

#### `get_stats()`

Get system statistics.

```python
stats = admin.get_stats()
```

**Returns:** Dictionary containing:
- `total-texts` (int): Total number of texts
- `total-vectors` (int): Total number of vectors
- `total-connections` (int): Total number of connections
- `database-size` (str): Database size
- `average-similarity` (float): Average similarity score

**Example:**
```python
stats = admin.get_stats()
print(f"Total texts: {stats['total-texts']}")
print(f"Database size: {stats['database-size']}")
```

#### `get_logs(limit=100)`

Get system logs.

```python
logs = admin.get_logs(limit=50)
```

**Parameters:**
- `limit` (int, optional): Number of log entries to retrieve. Default: 100

**Returns:** List of log entries

#### `get_text_info(text_id)`

Get detailed information about a specific text.

```python
info = admin.get_text_info(text_id=42)
```

**Parameters:**
- `text_id` (int): The text ID to query

**Returns:** Dictionary with detailed text information

---

## Visualization

The `ITSVisualizer` class provides visualization tools for similarity data. **Requires matplotlib and numpy.**

### Initialization

```python
from itsLib import ITSVisualizer

visualizer = ITSVisualizer(
    style="default",  # Matplotlib style (default: "default")
    dpi=100          # Figure DPI (default: 100)
)
```

**Parameters:**
- `style` (str, optional): Matplotlib style name. Default: "default"
- `dpi` (int, optional): Figure resolution. Default: 100

### Methods

#### `plot_heatmap(heatmap_data, save_path=None, title=None, show=True)`

Create a similarity heatmap visualization.

```python
from itsLib import ITSClient, ITSVisualizer

client = ITSClient("https://server.com")
visualizer = ITSVisualizer()

# Get heatmap data
heatmap = client.get_heatmap(42)

# Visualize
fig = visualizer.plot_heatmap(
    heatmap,
    save_path="heatmap.png",
    title="Similarity Analysis",
    show=False
)
```

**Parameters:**
- `heatmap_data` (dict): Heatmap data from `client.get_heatmap()`
- `save_path` (str, optional): Path to save the figure. Supports PNG, PDF, SVG
- `title` (str, optional): Custom title for the plot
- `show` (bool, optional): Whether to display the plot. Default: True

**Returns:** matplotlib Figure object

#### `plot_similarity_distribution(results, save_path=None)`

Create a histogram and box plot of similarity scores.

```python
results = [
    {"most-similar-percent": 0.85},
    {"most-similar-percent": 0.72},
    {"most-similar-percent": 0.91}
]

fig = visualizer.plot_similarity_distribution(
    results,
    save_path="distribution.png"
)
```

**Parameters:**
- `results` (list): List of results containing `most-similar-percent`
- `save_path` (str, optional): Path to save the figure

**Returns:** matplotlib Figure object

#### `plot_top_matches(results, top_n=10, save_path=None)`

Create a bar chart of top N similarity matches.

```python
results = [
    {"text-id": 1, "most-similar-percent": 0.95},
    {"text-id": 2, "most-similar-percent": 0.87}
]

fig = visualizer.plot_top_matches(
    results,
    top_n=10,
    save_path="top_matches.png"
)
```

**Parameters:**
- `results` (list): List of results with `text-id` and `most-similar-percent`
- `top_n` (int, optional): Number of top matches to show. Default: 10
- `save_path` (str, optional): Path to save the figure

**Returns:** matplotlib Figure object

#### `plot_summary_report(results, save_path=None)`

Create a comprehensive 4-panel summary report.

```python
fig = visualizer.plot_summary_report(
    results,
    save_path="report.png"
)
```

**Parameters:**
- `results` (list): List of plagiarism check results
- `save_path` (str, optional): Path to save the figure

**Returns:** matplotlib Figure object

**The report includes:**
1. Similarity score distribution histogram
2. Box plot of similarity scores
3. Top 10 matches bar chart
4. Statistical summary text panel

---

## Error Handling

itsLib provides specific exceptions for different error types:

```python
from itsLib.exceptions import (
    ITSException,           # Base exception
    ITSValidationError,     # Invalid input data
    ITSConnectionError,     # Network/connection issues
    ITSAuthError,          # Authentication failures
    ITSTimeoutError        # Request timeouts
)
```

### Exception Hierarchy

```
ITSException (base)
├── ITSValidationError  - Invalid parameters or data
├── ITSConnectionError  - Network or API errors
├── ITSAuthError       - Authentication/authorization errors
└── ITSTimeoutError    - Request timeout errors
```

### Example: Error Handling

```python
from itsLib import ITSClient
from itsLib.exceptions import ITSValidationError, ITSConnectionError, ITSTimeoutError

client = ITSClient("https://server.com")

try:
    result = client.check_text(
        content="",  # Empty content
        title="Test",
        author="Author"
    )
except ITSValidationError as e:
    print(f"Validation error: {e}")
except ITSConnectionError as e:
    print(f"Connection error: {e}")
except ITSTimeoutError as e:
    print(f"Timeout error: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

### Common Validation Errors

- Empty `content`, `title`, or `author` in `check_text()`
- Invalid `text_id` (not a positive integer)
- Empty lists in `bulk_upload()` or `bulk_delete()`
- Exceeding maximum limits (10,000 texts for bulk operations)

### Common Connection Errors

- Server unreachable
- Invalid API response
- HTTP error status codes (4xx, 5xx)

---

## Advanced Features

### Custom Timeout

```python
# Set a longer timeout for large uploads
admin = ITSAdmin(
    base_url="https://server.com",
    timeout=600  # 10 minutes
)
```

### Custom Batch Size

```python
# Use larger batches for faster processing (if server supports)
admin = ITSAdmin(
    base_url="https://server.com",
    batch_size=100  # 100 items per batch
)

# Upload 500 texts (will create 5 batches)
result = admin.bulk_upload(large_text_list)
```

### SSL Certificate Verification

The library automatically handles self-signed SSL certificates. If you need to enable verification:

```python
# Modify the session after initialization
client = ITSClient("https://server.com")
client.session.verify = True  # Enable SSL verification
```

---

## Examples

### Example 1: Basic Plagiarism Check

```python
from itsLib import ITSClient

client = ITSClient("https://plagiarism-server.com")

# Check a document
result = client.check_text(
    content="""
    Artificial intelligence (AI) is intelligence demonstrated by machines,
    in contrast to the natural intelligence displayed by humans and animals.
    Leading AI textbooks define the field as the study of "intelligent agents".
    """,
    title="AI Introduction",
    author="Student Name"
)

# Print results
print(f"Document ID: {result['text-id']}")
print(f"Sentences analyzed: {result['number-of-sentence']}")
print(f"Highest similarity: {result['most-similar-percent'] * 100:.1f}%")

if result['most-similar-percent'] > 0.7:
    print("⚠️ High similarity detected!")
```

### Example 2: Bulk Document Upload

```python
from itsLib import ITSAdmin

admin = ITSAdmin("https://plagiarism-server.com", batch_size=50)

# Prepare documents
documents = []
for i in range(100):
    documents.append({
        "content": f"Document content {i}. This is a sample text for testing.",
        "title": f"Document {i}",
        "author": f"Author {i}"
    })

# Upload (automatically batched)
results = admin.bulk_upload(documents)

# Print summary
print(f"Uploaded: {len(results)} documents")
successful = sum(1 for r in results if 'text-id' in r)
print(f"Successful: {successful}")
```

### Example 3: Heatmap Visualization

```python
from itsLib import ITSClient, ITSVisualizer

client = ITSClient("https://plagiarism-server.com")
visualizer = ITSVisualizer(dpi=150)

# Submit a text and get its heatmap
result = client.check_text(
    content="Sample text for analysis...",
    title="Test Document",
    author="Test User"
)

text_id = result['text-id']

# Get and visualize heatmap
heatmap = client.get_heatmap(text_id)
visualizer.plot_heatmap(
    heatmap,
    save_path=f"heatmap_{text_id}.png",
    title=f"Similarity Heatmap - Document {text_id}"
)

print(f"Heatmap saved as heatmap_{text_id}.png")
```

### Example 4: Complete Workflow with Cleanup

```python
from itsLib import ITSClient, ITSAdmin, ITSVisualizer

client = ITSClient("https://server.com")
admin = ITSAdmin("https://server.com")
visualizer = ITSVisualizer()

# 1. Upload documents
texts = [
    {"content": "Text 1...", "title": "Doc 1", "author": "Author 1"},
    {"content": "Text 2...", "title": "Doc 2", "author": "Author 2"}
]

results = admin.bulk_upload(texts)
text_ids = [r['text-id'] for r in results]

# 2. Analyze and visualize
for text_id in text_ids:
    heatmap = client.get_heatmap(text_id)
    visualizer.plot_heatmap(heatmap, save_path=f"heatmap_{text_id}.png")

# 3. Generate report
visualizer.plot_summary_report(results, save_path="summary_report.png")

# 4. Cleanup
admin.bulk_delete(text_ids)
print(f"Cleaned up {len(text_ids)} documents")
```

### Example 5: Error Handling and Retry Logic

```python
from itsLib import ITSClient
from itsLib.exceptions import ITSConnectionError, ITSTimeoutError
import time

client = ITSClient("https://server.com")

def check_text_with_retry(content, title, author, max_retries=3):
    """Check text with automatic retry on failures"""
    for attempt in range(max_retries):
        try:
            result = client.check_text(content, title, author)
            return result
        except ITSTimeoutError:
            print(f"Timeout on attempt {attempt + 1}, retrying...")
            time.sleep(2)
        except ITSConnectionError as e:
            print(f"Connection error on attempt {attempt + 1}: {e}")
            time.sleep(2)
    
    raise Exception(f"Failed after {max_retries} attempts")

# Use the retry function
result = check_text_with_retry(
    content="Document content...",
    title="My Document",
    author="Author Name"
)
```

### Example 6: Monitoring System Status

```python
from itsLib import ITSClient, ITSAdmin
import time

client = ITSClient("https://server.com")
admin = ITSAdmin("https://server.com")

def monitor_system(interval=60):
    """Monitor system status every interval seconds"""
    while True:
        try:
            status = client.get_status()
            stats = admin.get_stats()
            
            print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}]")
            print(f"  Server: {status['server-status']}")
            print(f"  Total texts: {status['num-of-texts']}")
            print(f"  Total vectors: {status['num-of-vectors']}")
            print(f"  Database size: {stats.get('database-size', 'N/A')}")
            print()
            
            time.sleep(interval)
        except KeyboardInterrupt:
            print("Monitoring stopped")
            break
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(interval)

# Start monitoring (press Ctrl+C to stop)
monitor_system(interval=30)
```

---

## Best Practices

### 1. Use Appropriate Batch Sizes

```python
# For local testing
admin = ITSAdmin("https://localhost", batch_size=20)

# For production servers
admin = ITSAdmin("https://server.com", batch_size=100)
```

### 2. Handle Errors Gracefully

```python
from itsLib.exceptions import ITSValidationError, ITSConnectionError

try:
    result = client.check_text(content, title, author)
except ITSValidationError as e:
    # Handle validation errors (usually user input issues)
    print(f"Invalid input: {e}")
except ITSConnectionError as e:
    # Handle connection errors (retry or alert)
    print(f"Connection failed: {e}")
```

### 3. Clean Up Test Data

```python
# Always delete test texts after use
test_results = admin.bulk_upload(test_texts)
test_ids = [r['text-id'] for r in test_results]

# ... perform tests ...

# Cleanup
admin.bulk_delete(test_ids)
```

### 4. Use Visualization Wisely

```python
# Don't display plots in batch operations
visualizer = ITSVisualizer()

for text_id in large_text_id_list:
    heatmap = client.get_heatmap(text_id)
    visualizer.plot_heatmap(
        heatmap,
        save_path=f"output/heatmap_{text_id}.png",
        show=False  # Don't display, just save
    )
```

### 5. Monitor Resource Usage

```python
# For very large operations, monitor progress
total = len(large_text_list)
for i, batch_start in enumerate(range(0, total, 100)):
    batch = large_text_list[batch_start:batch_start + 100]
    result = admin.bulk_upload(batch)
    print(f"Progress: {min(batch_start + 100, total)}/{total}")
```

---

## Troubleshooting

### Issue: SSL Certificate Errors

**Solution:** The library automatically disables SSL warnings for self-signed certificates. If you still encounter issues:

```python
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
```

### Issue: Timeout on Large Uploads

**Solution:** Increase the timeout and use smaller batch sizes:

```python
admin = ITSAdmin(
    base_url="https://server.com",
    timeout=900,      # 15 minutes
    batch_size=20     # Smaller batches
)
```

### Issue: Memory Issues with Large Batches

**Solution:** Use smaller batch sizes:

```python
admin = ITSAdmin("https://server.com", batch_size=10)
```

### Issue: matplotlib Not Found

**Solution:** Install visualization dependencies:

```bash
pip install matplotlib numpy
# or
pip install -e .[viz]
```

---

## API Reference Summary

### ITSClient Methods
- `check_text(content, title, author)` - Submit text for plagiarism check
- `get_status()` - Get server status
- `get_heatmap(text_id)` - Get similarity heatmap
- `delete_text(text_id)` - Delete a text

### ITSAdmin Methods
- `bulk_upload(texts)` - Upload multiple texts (auto-batch)
- `bulk_delete(text_ids)` - Delete multiple texts (auto-batch)
- `get_stats()` - Get system statistics
- `get_logs(limit)` - Get system logs
- `get_text_info(text_id)` - Get text details

### ITSVisualizer Methods
- `plot_heatmap(data, save_path, title, show)` - Create heatmap visualization
- `plot_similarity_distribution(results, save_path)` - Create distribution plots
- `plot_top_matches(results, top_n, save_path)` - Create bar chart of top matches
- `plot_summary_report(results, save_path)` - Create comprehensive report

---

## License

This library is part of the Plagiarism Detection System project.

## Support

For issues, questions, or contributions, please refer to the project repository.

---

**Version:** 1.0.0  
**Last Updated:** December 2025
