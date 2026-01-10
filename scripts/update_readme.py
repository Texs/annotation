#!/usr/bin/env python3
"""
Script to help maintain and improve the README.md file for satellite image annotation tools.
This script can help with formatting, organizing, and validating the content.
"""

import re
from typing import List, Dict


def validate_links(content: str) -> List[str]:
    """
    Extract and validate links from content.
    
    Args:
        content: Text content to scan for links
        
    Returns:
        List of found URLs
    """
    url_pattern = r'https?://[^\s"\')>]+'
    urls = re.findall(url_pattern, content)
    return urls


def format_section_content(content: str) -> str:
    """
    Format section content to improve readability and consistency.
    
    Args:
        content: Raw section content
        
    Returns:
        Formatted section content
    """
    # First, ensure proper spacing around list items (add a blank line before each list item if not present)
    content = re.sub(r'([^\n])\n(\s*\*)', r'\1\n\n\2', content)
    
    # Then normalize multiple blank lines to a single blank line
    content = re.sub(r'\n{3,}', '\n\n', content)
    
    # Remove leading/trailing whitespace but preserve content structure
    return content.strip()


def sort_annotation_tools(content: str) -> str:
    """
    Sort the lists of annotation tools alphabetically while preserving descriptions.
    Only sorts if the content appears to be a list of tools.
    
    Args:
        content: Content containing tool lists
        
    Returns:
        Content with sorted tool lists if applicable, otherwise unchanged
    """
    # Count list items to determine if this is a list-heavy section
    list_items = re.findall(r'^\s*\*', content, re.MULTILINE)
    
    if len(list_items) < 3:  # Only sort if we have at least 3 list items
        return content
    
    # Split content into lines and process list sections
    lines = content.split('\n')
    result_lines = []
    current_list = []
    outside_list = []
    in_list = False
    
    for line in lines:
        if line.strip().startswith('* ['):
            # Start of a tool list item
            if not in_list:
                # Flush any accumulated non-list content
                result_lines.extend(outside_list)
                outside_list = []
                in_list = True
            current_list.append(line)
        elif in_list and (line.strip().startswith('* ') or line.strip() == '' and len(current_list) > 0):
            # Continuation of list or empty line within list
            if line.strip():
                current_list.append(line)
            else:
                # Empty line ends the list
                current_list.sort(key=lambda x: re.sub(r'^\s*\* \[([^\]]+)\].*', r'\1', x.lower()) if '* [' in x else x.lower())
                result_lines.extend(current_list)
                result_lines.append(line)  # Keep the empty line
                current_list = []
                in_list = False
        else:
            # Non-list content
            if in_list:
                # End current list
                current_list.sort(key=lambda x: re.sub(r'^\s*\* \[([^\]]+)\].*', r'\1', x.lower()) if '* [' in x else x.lower())
                result_lines.extend(current_list)
                current_list = []
                in_list = False
            outside_list.append(line)
    
    # Handle any remaining content
    if current_list:
        current_list.sort(key=lambda x: re.sub(r'^\s*\* \[([^\]]+)\].*', r'\1', x.lower()) if '* [' in x else x.lower())
        result_lines.extend(current_list)
    if outside_list:
        result_lines.extend(outside_list)
    
    return '\n'.join(result_lines)


def check_consistency(content: str) -> List[str]:
    """
    Check for common consistency issues in the README.
    
    Args:
        content: Text content to check
        
    Returns:
        List of identified issues
    """
    issues = []
    
    # Check for inconsistent heading styles
    h1_count = len(re.findall(r'^#\s', content, re.MULTILINE))
    if h1_count > 1:
        issues.append("Multiple H1 headings detected")
    
    # Check for double spaces at end of lines (could indicate missing newlines)
    trailing_spaces = len(re.findall(r'  $', content, re.MULTILINE))
    if trailing_spaces > 0:
        issues.append(f"Found {trailing_spaces} lines with trailing double spaces")
    
    return issues


def main():
    """Main function to process the README file."""
    # Read the README file
    try:
        with open('/workspace/README.md', 'r', encoding='utf-8') as f:
            original_content = f.read()
    except FileNotFoundError:
        print("README.md file not found!")
        return
    
    print("Processing README.md...")
    
    # Extract sections (keeping the original logic)
    section_pattern = r'(## .+?)\n((?:(?!## ).)*?)(?=\n## |\Z)'
    matches = re.findall(section_pattern, original_content, re.DOTALL)
    
    sections = []
    for title, content in matches:
        sections.append({
            'title': title.strip(),
            'content': content.strip()
        })
    
    print(f"Found {len(sections)} sections")
    
    # Validate links
    all_links = []
    for section in sections:
        links = validate_links(section['content'])
        all_links.extend(links)
    print(f"Found {len(all_links)} links")
    
    # Check for consistency issues
    issues = check_consistency(original_content)
    if issues:
        print("Consistency issues found:")
        for issue in issues:
            print(f"  - {issue}")
    
    # Process each section selectively
    processed_content = original_content  # Start with original content
    
    for section in sections:
        title = section['title']
        original_section_content = section['content']
        
        # Apply formatting improvements only to specific sections
        if any(keyword in title.lower() for keyword in ['tools', 'formats', 'visualization', 'conversion']):
            formatted_content = format_section_content(original_section_content)
            
            # Apply sorting only to sections that look like tool lists
            if 'tools' in title.lower():
                formatted_content = sort_annotation_tools(formatted_content)
            
            # Replace the section content in the full document
            section_full = f"{title}\n{original_section_content}"
            section_replacement = f"{title}\n{formatted_content}"
            processed_content = processed_content.replace(section_full, section_replacement, 1)
    
    # Only write if there were actual changes
    if processed_content != original_content:
        with open('/workspace/README.md', 'w', encoding='utf-8') as f:
            f.write(processed_content)
        print("README.md updated with improvements!")
    else:
        print("No changes made to README.md")
    
    print("README.md processing completed!")


if __name__ == "__main__":
    main()