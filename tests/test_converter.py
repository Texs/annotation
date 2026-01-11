"""
Unit tests for the annotation converter module
"""

import pytest
import json
import xml.etree.ElementTree as ET
from src.annotation_tools.converter import AnnotationConverter


class TestAnnotationConverter:
    """Test cases for the AnnotationConverter class"""
    
    def test_coco_to_voc_basic(self):
        """Test basic COCO to VOC conversion"""
        converter = AnnotationConverter()
        
        # Sample COCO format data
        coco_data = {
            "info": {"description": "Test dataset"},
            "categories": [{"id": 1, "name": "person"}],
            "images": [{"id": 1, "file_name": "test.jpg", "width": 640, "height": 480}],
            "annotations": [
                {
                    "id": 1,
                    "image_id": 1,
                    "category_id": 1,
                    "bbox": [100, 150, 200, 250],  # x, y, width, height
                    "area": 50000,
                    "iscrowd": 0
                }
            ]
        }
        
        # Convert to VOC format
        voc_result = converter.coco_to_voc(coco_data)
        
        # Verify result is valid XML
        assert isinstance(voc_result, str)
        root = ET.fromstring(voc_result)
        assert root.tag == "annotation"
        
        # Check that object exists with correct properties
        obj = root.find("object")
        assert obj is not None
        
        name = obj.find("name")
        assert name is not None
        assert name.text == "1"  # Category ID from COCO
        
        bndbox = obj.find("bndbox")
        assert bndbox is not None
        assert bndbox.find("xmin").text == "100"
        assert bndbox.find("ymin").text == "150"
        assert bndbox.find("xmax").text == "300"  # 100 + 200
        assert bndbox.find("ymax").text == "400"  # 150 + 250
    
    def test_coco_to_voc_invalid_input(self):
        """Test COCO to VOC conversion with invalid input"""
        converter = AnnotationConverter()
        
        # Test with non-dictionary input
        with pytest.raises(ValueError):
            converter.coco_to_voc("invalid_input")
    
    def test_voc_to_coco_basic(self):
        """Test basic VOC to COCO conversion"""
        converter = AnnotationConverter()
        
        # Sample VOC XML format
        voc_xml = """<?xml version="1.0" encoding="utf-8"?>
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
        
        # Convert to COCO format
        coco_result = converter.voc_to_coco(voc_xml)
        
        # Verify structure
        assert isinstance(coco_result, dict)
        assert "info" in coco_result
        assert "categories" in coco_result
        assert "images" in coco_result
        assert "annotations" in coco_result
        
        # Check that we have the expected data
        assert len(coco_result["images"]) == 1
        assert len(coco_result["categories"]) == 1
        assert len(coco_result["annotations"]) == 1
        
        # Check the converted annotation
        annotation = coco_result["annotations"][0]
        assert annotation["bbox"] == [100, 150, 200, 250]  # xmin, ymin, width, height
        assert annotation["category_id"] == 1  # First category gets ID 1
    
    def test_yolo_to_coco_basic(self):
        """Test basic YOLO to COCO conversion"""
        converter = AnnotationConverter()
        
        # Sample YOLO format (normalized coordinates)
        yolo_data = [
            "0 0.5 0.5 0.2 0.3",  # class_id x_center y_center width height (normalized)
            "1 0.2 0.3 0.1 0.1"
        ]
        
        class_names = ["person", "car"]
        
        # Convert to COCO format
        coco_result = converter.yolo_to_coco(yolo_data, 640, 480, class_names)
        
        # Verify structure
        assert isinstance(coco_result, dict)
        assert "info" in coco_result
        assert "categories" in coco_result
        assert "images" in coco_result
        assert "annotations" in coco_result
        
        # Check categories
        assert len(coco_result["categories"]) == 2
        assert coco_result["categories"][0]["name"] == "person"
        assert coco_result["categories"][1]["name"] == "car"
        
        # Check annotations
        assert len(coco_result["annotations"]) == 2
        first_ann = coco_result["annotations"][0]
        second_ann = coco_result["annotations"][1]
        
        # Check first annotation (should be centered in image)
        # YOLO center (0.5, 0.5) with image size (640, 480) -> pixel center (320, 240)
        # Width 0.2 * 640 = 128, Height 0.3 * 480 = 144
        # So bbox should be [256, 168, 128, 144] (top-left corner at 256, 168)
        assert abs(first_ann["bbox"][0] - 256) < 1  # x
        assert abs(first_ann["bbox"][1] - 168) < 1  # y
        assert abs(first_ann["bbox"][2] - 128) < 1  # width
        assert abs(first_ann["bbox"][3] - 144) < 1  # height
        
        # Check category IDs
        assert first_ann["category_id"] == 0
        assert second_ann["category_id"] == 1