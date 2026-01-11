"""
Module for validating different annotation formats
"""

import json
import xml.etree.ElementTree as ET
from typing import Dict, Any, Union


class FormatValidator:
    """
    A class to validate different annotation formats such as
    COCO, Pascal VOC, YOLO, and GeoJSON.
    """
    
    def __init__(self):
        pass
    
    @staticmethod
    def validate_coco_format(data: Union[str, Dict[str, Any]]) -> bool:
        """
        Validate if the input is in proper COCO format
        
        Args:
            data: Either a JSON string or a dictionary containing COCO format data
            
        Returns:
            Boolean indicating if the format is valid
        """
        try:
            if isinstance(data, str):
                data = json.loads(data)
            
            if not isinstance(data, dict):
                return False
            
            # Check for required keys in COCO format
            required_keys = ["info", "images", "annotations", "categories"]
            for key in required_keys:
                if key not in data:
                    return False
            
            # Validate images structure
            if not isinstance(data["images"], list):
                return False
            
            for img in data["images"]:
                if not isinstance(img, dict) or "id" not in img or "width" not in img or "height" not in img:
                    return False
            
            # Validate annotations structure
            if not isinstance(data["annotations"], list):
                return False
            
            for ann in data["annotations"]:
                if not isinstance(ann, dict) or "id" not in ann or "image_id" not in ann or "category_id" not in ann:
                    return False
            
            # Validate categories structure
            if not isinstance(data["categories"], list):
                return False
            
            for cat in data["categories"]:
                if not isinstance(cat, dict) or "id" not in cat or "name" not in cat:
                    return False
            
            return True
            
        except (json.JSONDecodeError, TypeError, KeyError):
            return False
    
    @staticmethod
    def validate_voc_format(xml_string: str) -> bool:
        """
        Validate if the input is in proper Pascal VOC XML format
        
        Args:
            xml_string: String containing Pascal VOC XML
            
        Returns:
            Boolean indicating if the format is valid
        """
        try:
            root = ET.fromstring(xml_string)
            
            # Check for required elements in Pascal VOC format
            required_elements = ["filename", "size", "object"]
            for elem in required_elements[:-1]:  # All except "object" which may be multiple
                if root.find(elem) is None:
                    return False
            
            # Size element should have width, height, and depth
            size_elem = root.find("size")
            if size_elem is None:
                return False
            
            required_size_subelems = ["width", "height", "depth"]
            for subelem in required_size_subelems:
                if size_elem.find(subelem) is None:
                    return False
            
            # Should have at least one object
            if len(root.findall("object")) == 0:
                return False
            
            # Each object should have name and bndbox
            for obj in root.findall("object"):
                if obj.find("name") is None or obj.find("bndbox") is None:
                    return False
                
                # bndbox should have xmin, ymin, xmax, ymax
                bndbox = obj.find("bndbox")
                required_bndbox_subelems = ["xmin", "ymin", "xmax", "ymax"]
                for subelem in required_bndbox_subelems:
                    if bndbox.find(subelem) is None:
                        return False
            
            return True
            
        except ET.ParseError:
            return False
    
    @staticmethod
    def validate_yolo_format(lines: list) -> bool:
        """
        Validate if the input is in proper YOLO format
        
        Args:
            lines: List of strings, each representing a YOLO annotation line
            
        Returns:
            Boolean indicating if the format is valid
        """
        try:
            for line in lines:
                parts = line.strip().split()
                if len(parts) < 5:  # Need at least class_id x_center y_center width height
                    return False
                
                # Try to convert values to float to ensure they are numeric
                for i in range(1, 5):  # Skip class_id for now
                    float(parts[i])
                
                # Class ID should be integer
                int(parts[0])
                
                # Coordinates should be between 0 and 1 (normalized)
                for i in range(1, 5):
                    val = float(parts[i])
                    if val < 0.0 or val > 1.0:
                        return False
            
            return True
            
        except (ValueError, IndexError):
            return False