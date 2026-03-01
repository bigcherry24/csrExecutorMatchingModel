---
name: process-pdf
description: Extracts text, images, or data from PDF files. Use this skill to process PDF documents for content extraction, analysis, or conversion.
---

# When to use
Use this skill when you need to:
- Extract text content from a PDF.
- Extract images from a PDF.
- Convert a PDF to another format (e.g., text, JSON).
- Automate PDF data processing tasks.

# When NOT to use
Do NOT use this skill when:
- You only need to view a PDF without processing its content.
- The PDF is password-protected and you do not have the password.
- The task involves advanced PDF manipulation (e.g., merging, splitting, editing layouts) that requires specialized tools beyond simple extraction.

# Inputs required
- **PDF file path**: The absolute or relative path to the PDF file you want to process.
- **Processing type**: Specify what you want to extract (e.g., 'text', 'images', 'data').
- **Output format/path**: Where to save the extracted content or the desired output format.

# Workflow
1. **Identify the PDF**: Provide the path to the PDF file.
2. **Choose processing type**: Determine whether you need to extract text, images, or specific data fields.
3. **Specify output**: Define the desired output format (e.g., plain text file, directory for images, JSON) and the destination path.
4. **Execute processing**: Run the appropriate tool or script for the chosen processing type.
5. **Review output**: Verify the extracted content for accuracy and completeness.
