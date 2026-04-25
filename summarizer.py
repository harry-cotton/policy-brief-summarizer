"""
Policy Brief Summarizer
========================
A proof-of-concept tool that uses Claude to transform lengthy government
documents into structured executive summaries suitable for senior leadership.

Built to demonstrate government-relevant AI use cases using the Anthropic API.

Author: Harry Cotton
"""

import anthropic
import sys
import os


def summarize_document(file_path: str) -> str:
    """
    Reads a government document and produces a structured executive summary
    using Claude's API.

    The prompt is designed around the standard government briefing format:
    - BLUF (Bottom Line Up Front): The single most important takeaway
    - Key Findings: The core facts and conclusions from the document
    - Implications: What this means for the agency/stakeholders
    - Recommended Actions: Concrete next steps with owners if identifiable
    - Source Details: Document metadata for traceability

    This format was chosen because it mirrors how senior government leaders
    consume information — they need the conclusion first, supporting details
    second, and actionable next steps third.
    """

    # Read the input document
    with open(file_path, "r", encoding="utf-8") as f:
        document_text = f.read()

    # Initialize the Anthropic client
    # The client automatically looks for the ANTHROPIC_API_KEY environment variable
    client = anthropic.Anthropic()

    # System prompt: establishes Claude's role and output expectations
    # We're asking Claude to behave like an experienced government analyst
    # who knows how to distill complex documents for busy decision-makers
    system_prompt = """You are a senior government policy analyst with 20 years of 
experience preparing executive summaries for agency leadership. You specialize in 
distilling complex government documents — proposed rules, GAO reports, OMB memoranda, 
legislative analyses, and interagency policy documents — into clear, actionable briefs.

Your summaries follow the standard government briefing format and are written for 
a GS-15 / SES audience: people who are experienced, time-constrained, and need to 
make decisions based on your analysis.

Guidelines:
- Lead with the BLUF (Bottom Line Up Front) — one to two sentences maximum
- Be precise with facts, figures, and dates from the source document
- Flag any areas of ambiguity or missing information in the source
- Use plain language; avoid jargon unless it is standard in the policy domain
- Keep the total summary under 500 words unless the document is exceptionally complex
- Note any deadlines, comment periods, or time-sensitive elements prominently"""

    # User prompt: instructs Claude on the specific task and desired output format
    user_prompt = f"""Please produce a structured executive summary of the following 
government document. Use this format:

## BLUF (Bottom Line Up Front)
[One to two sentence summary of the single most important takeaway]

## Key Findings
[Bulleted list of the 3-5 most important facts, conclusions, or recommendations 
from the document]

## Implications
[What does this mean for the relevant agency, stakeholders, or the public? 
2-3 sentences]

## Recommended Actions
[Concrete next steps — include deadlines, responsible parties, or decision 
points if identifiable from the document]

## Source Details
- Document Title: [extracted from text]
- Issuing Organization: [extracted from text]  
- Date: [extracted from text]
- Document Type: [e.g., Proposed Rule, GAO Report, OMB Memo, etc.]

---

DOCUMENT TEXT:

{document_text}"""

    # Make the API call to Claude
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=system_prompt,
        messages=[
            {"role": "user", "content": user_prompt}
        ]
    )

    return message.content[0].text


def main():
    """
    Entry point: accepts a file path as a command-line argument,
    runs the summarizer, and prints the result.
    """

    # Check that the user provided a file path
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <path_to_document.txt>")
        print("Example: python summarizer.py sample_documents/gao_report.txt")
        sys.exit(1)

    file_path = sys.argv[1]

    # Verify the file exists
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    print(f"Reading document: {file_path}")
    print("Generating executive summary...\n")

    summary = summarize_document(file_path)

    print("=" * 60)
    print("EXECUTIVE SUMMARY")
    print("=" * 60)
    print(summary)
    print("=" * 60)

    # Also save the output to a file for reference
    output_path = file_path.replace(".txt", "_summary.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(summary)
    print(f"\nSummary saved to: {output_path}")


if __name__ == "__main__":
    main()
