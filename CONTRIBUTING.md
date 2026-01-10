# Contributing to Satellite Image Annotation Repository

Thank you for your interest in contributing to this repository! This guide outlines how to submit changes, report issues, and keep the repository up-to-date with the latest annotation tools and resources.

## Table of Contents
- [Code of Conduct](#code-of-conduct)
- [How to Contribute](#how-to-contribute)
- [Adding New Tools](#adding-new-tools)
- [Reporting Issues](#reporting-issues)
- [Style Guide](#style-guide)
- [Pull Request Process](#pull-request-process)

## Code of Conduct
Please follow our [Code of Conduct](CODE_OF_CONDUCT.md) to maintain a welcoming and respectful environment for everyone.

## How to Contribute

### Adding New Tools
When adding a new annotation tool, please include:
- **Name**: The official name of the tool
- **Link**: Direct URL to the tool or its documentation
- **Category**: Where it fits in our organization (open-source, cloud-hosted, etc.)
- **Description**: Brief description of the tool's main features
- **Satellite-specific features**: Whether it handles geotiffs, geojson, etc.
- **License**: Open source/commercial status

### Reporting Issues
- Broken links: Report through GitHub issues with the "broken-link" tag
- Outdated information: Include the correct information when possible
- Missing tools: Describe the tool and why it's relevant to satellite imagery

## Adding New Tools

To add a new tool, please follow this template:
```markdown
* [Tool Name](https://example.com/) -> Brief description including satellite-specific features
```

Organize your addition in the appropriate section based on the tool's primary function:
- Annotation tools with Geotiff support
- Open source annotation tools  
- Cloud hosted tools & services
- Annotation visualisation & conversion tools

## Style Guide

- Keep descriptions concise but informative
- Use consistent formatting: `[Name](link) -> description`
- Place new additions alphabetically within their sections when possible
- Verify all links work before submitting
- Include satellite-specific capabilities in descriptions

## Pull Request Process

1. Fork the repository and create your branch from `master`
2. Make sure your code follows the style guide
3. Test all links you've added or modified
4. Update the README with your changes
5. Submit a pull request with a clear description of your changes
6. Wait for review and address any feedback

Thank you for helping maintain this resource for the satellite image deep learning community!