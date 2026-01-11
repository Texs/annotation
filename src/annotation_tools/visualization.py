"""
Module for visualizing annotations on images
"""

import json
from typing import Dict, Any, List, Tuple
try:
    from PIL import Image, ImageDraw
except ImportError:
    Image = None
    ImageDraw = None


class AnnotationVisualizer:
    """
    A class to visualize annotations on satellite imagery.
    This includes drawing bounding boxes, polygons, and other annotation shapes.
    """
    
    def __init__(self):
        if Image is None or ImageDraw is None:
            raise ImportError("PIL/Pillow is required for visualization functionality")
    
    @staticmethod
    def draw_bounding_boxes(image_path: str, annotations: List[Dict[str, Any]], 
                          output_path: str = None) -> Image.Image:
        """
        Draw bounding boxes on an image based on annotations
        
        Args:
            image_path: Path to the input image
            annotations: List of annotation dictionaries with bbox information
                         Expected format: {"bbox": [x, y, width, height], "category": "name"}
            output_path: Optional path to save the output image
            
        Returns:
            PIL Image with drawn bounding boxes
        """
        # Load the image
        img = Image.open(image_path)
        draw = ImageDraw.Draw(img)
        
        # Define colors for different categories
        colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'pink']
        
        for i, ann in enumerate(annotations):
            bbox = ann.get('bbox', [])
            category = ann.get('category', '')
            
            if len(bbox) != 4:
                continue  # Skip invalid bounding boxes
            
            x, y, width, height = bbox
            color = colors[i % len(colors)]
            
            # Draw rectangle
            draw.rectangle([x, y, x + width, y + height], outline=color, width=2)
            
            # Draw label
            if category:
                draw.text((x, y - 10), category, fill=color)
        
        # Save if output path provided
        if output_path:
            img.save(output_path)
        
        return img
    
    @staticmethod
    def draw_polygons(image_path: str, annotations: List[Dict[str, Any]], 
                      output_path: str = None) -> Image.Image:
        """
        Draw polygons on an image based on annotations
        
        Args:
            image_path: Path to the input image
            annotations: List of annotation dictionaries with polygon information
                         Expected format: {"polygon": [[x1, y1], [x2, y2], ...], "category": "name"}
            output_path: Optional path to save the output image
            
        Returns:
            PIL Image with drawn polygons
        """
        # Load the image
        img = Image.open(image_path)
        draw = ImageDraw.Draw(img)
        
        # Define colors for different categories
        colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'pink']
        
        for i, ann in enumerate(annotations):
            polygon = ann.get('polygon', [])
            category = ann.get('category', '')
            
            if len(polygon) < 3:  # Need at least 3 points for a polygon
                continue  # Skip invalid polygons
            
            color = colors[i % len(colors)]
            
            # Draw polygon
            draw.polygon(polygon, outline=color, width=2)
            
            # Draw label near the first point
            if category:
                x, y = polygon[0]
                draw.text((x, y - 10), category, fill=color)
        
        # Save if output path provided
        if output_path:
            img.save(output_path)
        
        return img
    
    @staticmethod
    def visualize_coco_annotations(image_path: str, coco_annotation: Dict[str, Any], 
                                  image_id: int, output_path: str = None) -> Image.Image:
        """
        Visualize COCO format annotations on an image
        
        Args:
            image_path: Path to the input image
            coco_annotation: Complete COCO annotation dictionary
            image_id: ID of the image to visualize annotations for
            output_path: Optional path to save the output image
            
        Returns:
            PIL Image with drawn annotations
        """
        # Get the image
        img = Image.open(image_path)
        draw = ImageDraw.Draw(img)
        
        # Get categories mapping
        categories = {cat['id']: cat['name'] for cat in coco_annotation.get('categories', [])}
        
        # Define colors for different categories
        colors = ['red', 'blue', 'green', 'yellow', 'purple', 'orange', 'pink']
        
        # Find annotations for this image
        image_annotations = [
            ann for ann in coco_annotation.get('annotations', []) 
            if ann.get('image_id') == image_id
        ]
        
        for i, ann in enumerate(image_annotations):
            bbox = ann.get('bbox', [])
            category_id = ann.get('category_id')
            category_name = categories.get(category_id, f'ID:{category_id}')
            
            if len(bbox) != 4:
                continue  # Skip invalid bounding boxes
            
            x, y, width, height = bbox
            color = colors[i % len(colors)]
            
            # Draw rectangle
            draw.rectangle([x, y, x + width, y + height], outline=color, width=2)
            
            # Draw label
            draw.text((x, y - 10), category_name, fill=color)
        
        # Save if output path provided
        if output_path:
            img.save(output_path)
        
        return img