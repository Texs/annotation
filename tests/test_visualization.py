"""
Unit tests for the visualization module
"""

import pytest
import os
from unittest.mock import patch, MagicMock
from PIL import Image
from src.annotation_tools.visualization import AnnotationVisualizer


class TestAnnotationVisualizer:
    """Test cases for the AnnotationVisualizer class"""
    
    def setup_method(self):
        """Create a temporary image for testing"""
        # Create a temporary test image
        self.test_image_path = "/tmp/test_image.jpg"
        img = Image.new("RGB", (640, 480), color="red")
        img.save(self.test_image_path)
        
        self.output_image_path = "/tmp/output_test_image.jpg"
    
    def teardown_method(self):
        """Clean up temporary files"""
        if os.path.exists(self.test_image_path):
            os.remove(self.test_image_path)
        if os.path.exists(self.output_image_path):
            os.remove(self.output_image_path)
    
    def test_draw_bounding_boxes(self):
        """Test drawing bounding boxes on an image"""
        # Sample annotations
        annotations = [
            {"bbox": [50, 50, 100, 100], "category": "person"},
            {"bbox": [200, 150, 80, 60], "category": "car"}
        ]
        
        # Test the function
        result_img = AnnotationVisualizer.draw_bounding_boxes(
            self.test_image_path, 
            annotations, 
            self.output_image_path
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
        
        # Verify output file was created
        assert os.path.exists(self.output_image_path)
    
    def test_draw_bounding_boxes_no_output_path(self):
        """Test drawing bounding boxes without specifying output path"""
        # Sample annotations
        annotations = [
            {"bbox": [50, 50, 100, 100], "category": "person"}
        ]
        
        # Test the function
        result_img = AnnotationVisualizer.draw_bounding_boxes(
            self.test_image_path, 
            annotations
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
        
        # Output file should not exist since no path was provided
        assert not os.path.exists(self.output_image_path)
    
    def test_draw_bounding_boxes_invalid_bbox(self):
        """Test drawing bounding boxes with invalid bbox format"""
        # Sample annotations with invalid bbox
        annotations = [
            {"bbox": [50, 50, 100], "category": "person"},  # Only 3 values instead of 4
            {"bbox": [200, 150, 80, 60], "category": "car"}  # Valid bbox
        ]
        
        # Test the function - should skip invalid bbox and process valid one
        result_img = AnnotationVisualizer.draw_bounding_boxes(
            self.test_image_path, 
            annotations
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
    
    def test_draw_polygons(self):
        """Test drawing polygons on an image"""
        # Sample annotations with polygons
        annotations = [
            {
                "polygon": [[50, 50], [150, 50], [150, 150], [50, 150]],  # Square
                "category": "building"
            },
            {
                "polygon": [[200, 200], [250, 200], [275, 250], [225, 275]],  # Irregular shape
                "category": "tree"
            }
        ]
        
        # Test the function
        result_img = AnnotationVisualizer.draw_polygons(
            self.test_image_path, 
            annotations, 
            self.output_image_path
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
        
        # Verify output file was created
        assert os.path.exists(self.output_image_path)
    
    def test_draw_polygons_invalid_polygon(self):
        """Test drawing polygons with invalid polygon format"""
        # Sample annotations with invalid polygon
        annotations = [
            {"polygon": [[50, 50], [150, 50]], "category": "building"},  # Only 2 points (not a polygon)
            {"polygon": [[200, 200], [250, 200], [275, 250]], "category": "tree"}  # Valid triangle
        ]
        
        # Test the function - should skip invalid polygon and process valid one
        result_img = AnnotationVisualizer.draw_polygons(
            self.test_image_path, 
            annotations
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
    
    def test_visualize_coco_annotations(self):
        """Test visualizing COCO format annotations"""
        # Sample COCO format data
        coco_annotation = {
            "info": {"description": "Test dataset"},
            "categories": [
                {"id": 1, "name": "person"},
                {"id": 2, "name": "car"}
            ],
            "images": [
                {"id": 1, "file_name": "test.jpg", "width": 640, "height": 480}
            ],
            "annotations": [
                {
                    "id": 1,
                    "image_id": 1,
                    "category_id": 1,
                    "bbox": [50, 50, 100, 100],
                    "area": 10000,
                    "iscrowd": 0
                },
                {
                    "id": 2,
                    "image_id": 1,
                    "category_id": 2,
                    "bbox": [200, 150, 80, 60],
                    "area": 4800,
                    "iscrowd": 0
                }
            ]
        }
        
        # Test the function
        result_img = AnnotationVisualizer.visualize_coco_annotations(
            self.test_image_path, 
            coco_annotation, 
            image_id=1,
            output_path=self.output_image_path
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
        
        # Verify output file was created
        assert os.path.exists(self.output_image_path)
    
    def test_visualize_coco_annotations_missing_category(self):
        """Test visualizing COCO annotations with missing category"""
        # Sample COCO format data with missing category name
        coco_annotation = {
            "info": {"description": "Test dataset"},
            "categories": [
                {"id": 1, "name": "person"}
                # Missing category with id 2
            ],
            "images": [
                {"id": 1, "file_name": "test.jpg", "width": 640, "height": 480}
            ],
            "annotations": [
                {
                    "id": 1,
                    "image_id": 1,
                    "category_id": 3,  # Category ID not in categories
                    "bbox": [50, 50, 100, 100],
                    "area": 10000,
                    "iscrowd": 0
                }
            ]
        }
        
        # Test the function - should handle missing category gracefully
        result_img = AnnotationVisualizer.visualize_coco_annotations(
            self.test_image_path, 
            coco_annotation, 
            image_id=1
        )
        
        # Verify result
        assert result_img is not None
        assert result_img.size == (640, 480)
    
    @patch('src.annotation_tools.visualization.Image')
    @patch('src.annotation_tools.visualization.ImageDraw')
    def test_import_error_handling(self, mock_imagedraw, mock_image):
        """Test that ImportError is raised when PIL is not available"""
        # Mock PIL imports to simulate missing PIL
        import sys
        original_modules = {}
        
        # Temporarily remove PIL modules from sys.modules
        pil_modules = ['PIL', 'PIL.Image', 'PIL.ImageDraw']
        for mod in pil_modules:
            if mod in sys.modules:
                original_modules[mod] = sys.modules[mod]
                del sys.modules[mod]
        
        try:
            # Now try to import the module - this should work because imports happen inside the class methods
            from src.annotation_tools.visualization import AnnotationVisualizer as AV
            
            # Mock the PIL components to simulate them being unavailable during runtime
            with patch('src.annotation_tools.visualization.Image') as mock_img:
                with patch('src.annotation_tools.visualization.ImageDraw') as mock_draw:
                    # Set the mocks to None to simulate ImportError
                    mock_img.__bool__ = lambda self: False
                    mock_img.__nonzero__ = lambda self: False
                    mock_draw.__bool__ = lambda self: False
                    mock_draw.__nonzero__ = lambda self: False
                    
                    # Temporarily modify the module to simulate the ImportError condition
                    import src.annotation_tools.visualization as viz_module
                    original_image = viz_module.Image
                    original_imagedraw = viz_module.ImageDraw
                    viz_module.Image = None
                    viz_module.ImageDraw = None
                    
                    try:
                        # This should raise ImportError
                        with pytest.raises(ImportError):
                            av = AV()
                    finally:
                        # Restore original values
                        viz_module.Image = original_image
                        viz_module.ImageDraw = original_imagedraw
        finally:
            # Restore original modules
            for mod, orig in original_modules.items():
                sys.modules[mod] = orig