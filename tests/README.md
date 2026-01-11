# Unit Tests for Satellite Annotation Tools

This directory contains unit tests for the `annotation_tools` package, which provides utilities for working with annotation formats commonly used in satellite imagery processing.

## Test Structure

The tests are organized into three main modules:

### 1. Test Converter (`test_converter.py`)
Tests for the `AnnotationConverter` class which handles conversion between different annotation formats:
- COCO to Pascal VOC XML
- Pascal VOC XML to COCO
- YOLO to COCO

### 2. Test Format Validator (`test_format_validator.py`)
Tests for the `FormatValidator` class which validates different annotation formats:
- COCO format validation
- Pascal VOC XML format validation  
- YOLO format validation

### 3. Test Visualization (`test_visualization.py`)
Tests for the `AnnotationVisualizer` class which draws annotations on images:
- Drawing bounding boxes
- Drawing polygons
- Visualizing COCO format annotations

## Running Tests

To run all tests:

```bash
python -m pytest tests/
```

To run tests with verbose output:

```bash
python -m pytest tests/ -v
```

To run tests with coverage report:

```bash
python -m pytest tests/ --cov=src.annotation_tools --cov-report=html
```

## Test Coverage

Current test coverage is approximately 93%, with specific coverage for each module:
- `__init__.py`: 100%
- `converter.py`: 96%
- `format_validator.py`: 88%
- `visualization.py`: 94%

## Requirements

The tests require the following packages:
- `pytest`
- `Pillow` (for visualization tests)
- `pytest-cov` (for coverage reports)

These can be installed via:
```bash
pip install -e ".[test]"
```

from the project root directory.