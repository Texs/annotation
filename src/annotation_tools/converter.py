"""
Module for converting between different annotation formats
"""

import json
import xml.etree.ElementTree as ET
from typing import Dict, List, Any


class AnnotationConverter:
    """
    A class to handle conversion between different annotation formats
    such as COCO, Pascal VOC, YOLO, and GeoJSON.
    """
    
    def __init__(self):
        pass
    
    @staticmethod
    def coco_to_voc(coco_annotations: Dict[str, Any]) -> str:
        """
        Convert COCO format annotations to Pascal VOC XML format
        
        Args:
            coco_annotations: Dictionary containing COCO format annotations
            
        Returns:
            String representation of Pascal VOC XML
        """
        # Basic implementation placeholder
        if not isinstance(coco_annotations, dict):
            raise ValueError("COCO annotations must be a dictionary")
        
        # Create a basic XML structure
        root = ET.Element("annotation")
        
        # Add basic elements
        folder = ET.SubElement(root, "folder")
        folder.text = "images"
        
        filename = ET.SubElement(root, "filename")
        filename.text = "unknown.jpg"
        
        size = ET.SubElement(root, "size")
        width = ET.SubElement(size, "width")
        width.text = "640"
        height = ET.SubElement(size, "height")
        height.text = "480"
        depth = ET.SubElement(size, "depth")
        depth.text = "3"
        
        # Process annotations if present
        if "annotations" in coco_annotations:
            for ann in coco_annotations["annotations"]:
                obj = ET.SubElement(root, "object")
                
                name = ET.SubElement(obj, "name")
                name.text = str(ann.get("category_id", "unknown"))
                
                bndbox = ET.SubElement(obj, "bndbox")
                xmin = ET.SubElement(bndbox, "xmin")
                ymin = ET.SubElement(bndbox, "ymin")
                xmax = ET.SubElement(bndbox, "xmax")
                ymax = ET.SubElement(bndbox, "ymax")
                
                # Extract bbox coordinates from COCO format [x, y, width, height]
                bbox = ann.get("bbox", [0, 0, 100, 100])
                xmin.text = str(int(bbox[0]))
                ymin.text = str(int(bbox[1]))
                xmax.text = str(int(bbox[0] + bbox[2]))
                ymax.text = str(int(bbox[1] + bbox[3]))
        
        return ET.tostring(root, encoding="unicode")
    
    @staticmethod
    def voc_to_coco(voc_xml: str) -> Dict[str, Any]:
        """
        Convert Pascal VOC XML format to COCO format
        
        Args:
            voc_xml: String containing Pascal VOC XML
            
        Returns:
            Dictionary containing COCO format annotations
        """
        root = ET.fromstring(voc_xml)
        
        coco_dict = {
            "info": {
                "description": "Converted from Pascal VOC",
                "version": "1.0"
            },
            "categories": [],
            "images": [],
            "annotations": []
        }
        
        # Extract image info
        image_info = {
            "id": 1,
            "file_name": root.find("filename").text if root.find("filename") is not None else "unknown.jpg",
            "width": int(root.find("size/width").text) if root.find("size/width") is not None else 0,
            "height": int(root.find("size/height").text) if root.find("size/height") is not None else 0
        }
        coco_dict["images"].append(image_info)
        
        # Extract objects
        annotation_id = 1
        for obj in root.findall("object"):
            name = obj.find("name").text
            bndbox = obj.find("bndbox")
            
            # Create category if not exists
            cat_exists = False
            for cat in coco_dict["categories"]:
                if cat["name"] == name:
                    cat_exists = True
                    cat_id = cat["id"]
                    break
            
            if not cat_exists:
                cat_id = len(coco_dict["categories"]) + 1
                coco_dict["categories"].append({
                    "id": cat_id,
                    "name": name
                })
            
            # Extract bounding box
            xmin = int(float(bndbox.find("xmin").text))
            ymin = int(float(bndbox.find("ymin").text))
            xmax = int(float(bndbox.find("xmax").text))
            ymax = int(float(bndbox.find("ymax").text))
            
            bbox_width = xmax - xmin
            bbox_height = ymax - ymin
            
            annotation = {
                "id": annotation_id,
                "image_id": 1,
                "category_id": cat_id,
                "bbox": [xmin, ymin, bbox_width, bbox_height],
                "area": bbox_width * bbox_height,
                "iscrowd": 0
            }
            
            coco_dict["annotations"].append(annotation)
            annotation_id += 1
        
        return coco_dict
    
    @staticmethod
    def yolo_to_coco(yolo_data: List[str], image_width: int, image_height: int, 
                     class_names: List[str]) -> Dict[str, Any]:
        """
        Convert YOLO format annotations to COCO format
        
        Args:
            yolo_data: List of strings, each representing a YOLO annotation line
            image_width: Width of the image
            image_height: Height of the image
            class_names: List of class names corresponding to class IDs
            
        Returns:
            Dictionary containing COCO format annotations
        """
        coco_dict = {
            "info": {
                "description": "Converted from YOLO format",
                "version": "1.0"
            },
            "categories": [],
            "images": [{
                "id": 1,
                "file_name": "unknown.jpg",
                "width": image_width,
                "height": image_height
            }],
            "annotations": []
        }
        
        # Add categories
        for i, name in enumerate(class_names):
            coco_dict["categories"].append({
                "id": i,
                "name": name
            })
        
        # Process YOLO annotations
        annotation_id = 1
        for line in yolo_data:
            parts = line.strip().split()
            if len(parts) >= 5:  # class_id x_center y_center width height
                class_id = int(parts[0])
                x_center = float(parts[1])
                y_center = float(parts[2])
                width = float(parts[3])
                height = float(parts[4])
                
                # Convert normalized coordinates to pixel coordinates
                x_center *= image_width
                y_center *= image_height
                width *= image_width
                height *= image_height
                
                # Calculate bounding box
                xmin = x_center - width / 2
                ymin = y_center - height / 2
                xmax = x_center + width / 2
                ymax = y_center + height / 2
                
                annotation = {
                    "id": annotation_id,
                    "image_id": 1,
                    "category_id": class_id,
                    "bbox": [xmin, ymin, width, height],
                    "area": width * height,
                    "iscrowd": 0
                }
                
                coco_dict["annotations"].append(annotation)
                annotation_id += 1
        
        return coco_dict