# Policy Brief Summarizer

A proof-of-concept tool that uses the Anthropic Claude API to transform lengthy government documents into structured executive summaries formatted for senior leadership.

## Why This Matters

Federal agencies produce thousands of pages of policy documents, proposed rules, GAO reports, and interagency memoranda each year. Senior leaders — from GS-15s to political appointees — are expected to absorb this information and make decisions quickly. In practice, most rely on staff-written summaries that take hours to prepare and vary widely in quality and format.

This tool demonstrates how Claude can automate the first draft of that process, producing consistent, well-structured executive summaries that follow the standard government briefing format (BLUF, Key Findings, Implications, Recommended Actions) in seconds rather than hours.

## How It Works

1. Feed the tool a plain-text government document
2. Claude analyzes the full document using a carefully designed prompt that emulates a senior government policy analyst
3. The tool outputs a structured summary in standard briefing format

The prompt engineering is intentional — Claude is instructed to:
- Lead with the Bottom Line Up Front (BLUF), as government leaders expect
- Extract specific facts, figures, and deadlines rather than vague generalities
- Flag ambiguity or missing information rather than filling gaps with assumptions
- Keep summaries concise (under 500 words) for executive consumption

## Setup

### Prerequisites
- Python 3.10+
- An Anthropic API key ([get one here](https://console.anthropic.com))

### Installation

```bash
pip install anthropic
```

### Set your API key

On Windows (Command Prompt):
```bash
set ANTHROPIC_API_KEY=your-api-key-here
```

On Mac/Linux:
```bash
export ANTHROPIC_API_KEY=your-api-key-here
```

## Usage

```bash
python summarizer.py sample_documents/omb_ai_memo.txt
```

The tool prints the summary to the console and saves it alongside the original file with a `_summary.txt` suffix.

## Sample Output

See the `sample_documents/` folder for example inputs and their generated summaries.

## Prompt Design Notes

The system prompt establishes Claude as a senior government policy analyst because the quality of a summary depends heavily on understanding the audience. A summary for a Hill staffer looks different from one for an agency CIO. By anchoring Claude in a specific persona with domain expertise, the outputs are more consistently useful.

Key design choices:
- **BLUF-first format**: Mirrors how government leaders actually consume information — conclusion first, evidence second
- **Word limit**: Senior leaders won't read a 2-page summary of a 10-page memo. The 500-word cap forces prioritization.
- **Source metadata extraction**: Traceability matters in government — every summary should link back to its source document
- **Ambiguity flagging**: In government, what a document *doesn't* say is often as important as what it does. Claude is instructed to surface gaps rather than paper over them.

## Potential Extensions

- **Batch processing**: Summarize an entire folder of documents at once
- **Comparison mode**: Compare two versions of a policy document and highlight changes
- **Classification tagging**: Auto-tag summaries by policy domain (cybersecurity, procurement, workforce, etc.)
- **Multi-format input**: Add PDF and DOCX parsing for real-world document formats

## Author

Harry Cotton — built as a portfolio project demonstrating government-relevant AI applications using the Anthropic Claude API.
