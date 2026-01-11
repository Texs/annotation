"""
Unit tests for the format validator module
"""

import pytest
import json
import xml.etree.ElementTree as ET
from src.annotation_tools.format_validator import FormatValidator


class TestFormatValidator:
    """Test cases for the FormatValidator class"""
    
    def test_validate_coco_format_valid_dict(self):
        """Test validation of valid COCO format dictionary"""
        validator = FormatValidator()
        
        # Valid COCO format
        valid_coco = {
            "info": {"description": "Test dataset"},
            "images": [{"id": 1, "width": 640, "height": 480, "file_name": "test.jpg"}],
            "annotations": [{"id": 1, "image_id": 1, "category_id": 1}],
            "categories": [{"id": 1, "name": "person"}]
        }
        
        assert validator.validate_coco_format(valid_coco) is True
    
    def test_validate_coco_format_valid_json_string(self):
        """Test validation of valid COCO format JSON string"""
        validator = FormatValidator()
        
        # Valid COCO format as JSON string
        valid_coco = {
            "info": {"description": "Test dataset"},
            "images": [{"id": 1, "width": 640, "height": 480, "file_name": "test.jpg"}],
            "annotations": [{"id": 1, "image_id": 1, "category_id": 1}],
            "categories": [{"id": 1, "name": "person"}]
        }
        
        json_string = json.dumps(valid_coco)
        assert validator.validate_coco_format(json_string) is True
    
    def test_validate_coco_format_missing_key(self):
        """Test validation of COCO format with missing required key"""
        validator = FormatValidator()
        
        # Invalid COCO format - missing 'categories'
        invalid_coco = {
            "info": {"description": "Test dataset"},
            "images": [{"id": 1, "width": 640, "height": 480, "file_name": "test.jpg"}],
            "annotations": [{"id": 1, "image_id": 1, "category_id": 1}]
            # Missing 'categories' key
        }
        
        assert validator.validate_coco_format(invalid_coco) is False
    
    def test_validate_coco_format_invalid_structure(self):
        """Test validation of COCO format with invalid structure"""
        validator = FormatValidator()
        
        # Invalid structure - images is not a list
        invalid_coco = {
            "info": {"description": "Test dataset"},
            "images": {"id": 1, "width": 640, "height": 480},  # Should be a list
            "annotations": [{"id": 1, "image_id": 1, "category_id": 1}],
            "categories": [{"id": 1, "name": "person"}]
        }
        
        assert validator.validate_coco_format(invalid_coco) is False
    
    def test_validate_coco_format_invalid_json_string(self):
        """Test validation of invalid COCO format JSON string"""
        validator = FormatValidator()
        
        # Invalid JSON string
        invalid_json = '{"invalid": json}'
        assert validator.validate_coco_format(invalid_json) is False
    
    def test_validate_voc_format_valid(self):
        """Test validation of valid VOC format"""
        validator = FormatValidator()
        
        # Valid VOC XML
        valid_voc = """<?xml version="1.0" encoding="utf-8"?>
        <annotation>
            <folder>images</folder>
            <filename>test.jpg</filename>
            <size>
                <width>640</width>
                <height>480</height>
                <depth>3</depth>
            </size>
            <object>
                <name>person</name>
                <bndbox>
                    <xmin>100</xmin>
                    <ymin>150</ymin>
                    <xmax>300</xmax>
                    <ymax>400</ymax>
                </bndbox>
            </object>
        </annotation>"""
        
        assert validator.validate_voc_format(valid_voc) is True
    
    def test_validate_voc_format_missing_element(self):
        """Test validation of VOC format with missing required element"""
        validator = FormatValidator()
        
        # Invalid VOC XML - missing 'filename'
        invalid_voc = """<?xml version="1.0" encoding="utf-8"?>
        <annotation>
            <size>
                <width>640</width>
                <height>480</height>
                <depth>3</depth>
            </size>
            <object>
                <name>person</name>
                <bndbox>
                    <xmin>100</xmin>
                    <ymin>150</ymin>
                    <xmax>300</xmax>
                    <ymax>400</ymax>
                </bndbox>
            </object>
        </annotation>"""
        
        assert validator.validate_voc_format(invalid_voc) is False
    
    def test_validate_voc_format_missing_size_sub_element(self):
        """Test validation of VOC format with missing size sub-element"""
        validator = FormatValidator()
        
        # Invalid VOC XML - missing 'width' in size
        invalid_voc = """<?xml version="1.0" encoding="utf-8"?>
        <annotation>
            <folder>images</folder>
            <filename>test.jpg</filename>
            <size>
                <height>480</height>
                <depth>3</depth>
            </size>
            <object>
                <name>person</name>
                <bndbox>
                    <xmin>100</xmin>
                    <ymin>150</ymin>
                    <xmax>300</xmax>
                    <ymax>400</ymax>
                </bndbox>
            </object>
        </annotation>"""
        
        assert validator.validate_voc_format(invalid_voc) is False
    
    def test_validate_voc_format_invalid_xml(self):
        """Test validation of invalid VOC XML"""
        validator = FormatValidator()
        
        # Invalid XML
        invalid_xml = "<invalid><xml>"
        assert validator.validate_voc_format(invalid_xml) is False
    
    def test_validate_yolo_format_valid(self):
        """Test validation of valid YOLO format"""
        validator = FormatValidator()
        
        # Valid YOLO format lines
        valid_yolo = [
            "0 0.5 0.5 0.2 0.3",  # class_id x_center y_center width height
            "1 0.2 0.3 0.1 0.1"
        ]
        
        assert validator.validate_yolo_format(valid_yolo) is True
    
    def test_validate_yolo_format_invalid_coordinate(self):
        """Test validation of YOLO format with invalid coordinate"""
        validator = FormatValidator()
        
        # Invalid YOLO format - coordinate outside 0-1 range
        invalid_yolo = [
            "0 1.5 0.5 0.2 0.3"  # x_center > 1.0
        ]
        
        assert validator.validate_yolo_format(invalid_yolo) is False
    
    def test_validate_yolo_format_insufficient_values(self):
        """Test validation of YOLO format with insufficient values"""
        validator = FormatValidator()
        
        # Invalid YOLO format - not enough values
        invalid_yolo = [
            "0 0.5 0.5 0.2"  # Only 4 values instead of 5+
        ]
        
        assert validator.validate_yolo_format(invalid_yolo) is False
    
    def test_validate_yolo_format_non_numeric(self):
        """Test validation of YOLO format with non-numeric values"""
        validator = FormatValidator()
        
        # Invalid YOLO format - non-numeric values
        invalid_yolo = [
            "0 abc 0.5 0.2 0.3"
        ]
        
        assert validator.validate_yolo_format(invalid_yolo) is False