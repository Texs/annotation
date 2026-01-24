"""
Example usage of the Satellite Image Annotation Performance Optimizer

This script demonstrates practical applications of the performance optimization techniques
for satellite image annotation workflows.
"""

import os
import tempfile
import numpy as np
import cv2
from performance_optimization import (
    SatelliteImageOptimizer, 
    BatchProcessor, 
    parallel_annotation_validation,
    optimize_geotiff_reading,
    get_optimization_suggestions
)

def create_sample_images(num_images=5, size=(1024, 1024)):
    """Create sample images for demonstration purposes"""
    temp_dir = tempfile.mkdtemp()
    image_paths = []
    
    for i in range(num_images):
        # Create a random image for demonstration
        img = np.random.randint(0, 255, (*size, 3), dtype=np.uint8)
        img_path = os.path.join(temp_dir, f"sample_{i}.jpg")
        cv2.imwrite(img_path, img)
        image_paths.append(img_path)
    
    return image_paths, temp_dir

def demo_basic_optimizations():
    """Demonstrate basic performance optimizations"""
    print("=" * 60)
    print("DEMONSTRATING BASIC PERFORMANCE OPTIMIZATIONS")
    print("=" * 60)
    
    # Create sample images
    image_paths, temp_dir = create_sample_images(5)
    
    # Initialize optimizer
    optimizer = SatelliteImageOptimizer()
    
    print("\n1. BATCH IMAGE RESIZING:")
    print("-" * 30)
    resized_images = optimizer.batch_resize(image_paths, (512, 512))
    print(f"Resized {len(resized_images)} images to 512x512")
    
    print("\n2. MEMORY USAGE MONITORING:")
    print("-" * 30)
    memory_used = optimizer.optimize_memory_usage()
    print(f"Memory usage after operations: {memory_used / 1024 / 1024:.2f} MB")
    
    # Cleanup
    for path in image_paths:
        if os.path.exists(path):
            os.remove(path)
    os.rmdir(temp_dir)

def demo_geojson_processing():
    """Demonstrate memory-efficient GeoJSON processing"""
    print("\n" + "=" * 60)
    print("DEMONSTRATING GEOJSON PROCESSING OPTIMIZATION")
    print("=" * 60)
    
    # Create sample GeoJSON-like data
    sample_geojson = []
    for i in range(2500):  # Simulate a large dataset
        feature = {
            "id": i,
            "type": "Feature",
            "geometry": {
                "type": "Polygon",
                "coordinates": [[[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]]]
            },
            "properties": {"class": "building", "confidence": 0.95}
        }
        sample_geojson.append(feature)
    
    optimizer = SatelliteImageOptimizer()
    
    print(f"\nProcessing {len(sample_geojson)} GeoJSON features...")
    processed_data = optimizer.memory_efficient_geojson_processing(sample_geojson)
    print(f"Successfully processed {len(processed_data)} features in chunks")
    
    # Show memory usage
    optimizer.optimize_memory_usage()

def demo_format_conversions():
    """Demonstrate fast format conversions"""
    print("\n" + "=" * 60)
    print("DEMONSTRATING FORMAT CONVERSION OPTIMIZATIONS")
    print("=" * 60)
    
    # Sample annotations
    sample_annotations = [
        {
            "id": i,
            "bbox": [10, 10, 100, 100],
            "category_id": 1,
            "area": 900,
            "iscrowd": 0
        } 
        for i in range(10)
    ]
    
    optimizer = SatelliteImageOptimizer()
    
    print("\nConverting annotations to different formats:")
    
    # Convert to COCO format
    coco_annotations = optimizer.fast_format_conversion(sample_annotations, 'coco')
    print(f"COCO format: {len(coco_annotations)} annotations")
    
    # Convert to YOLO format
    yolo_annotations = optimizer.fast_format_conversion(sample_annotations, 'yolo')
    print(f"YOLO format: {len(yolo_annotations)} annotations")
    
    # Convert to Pascal VOC format
    voc_annotations = optimizer.fast_format_conversion(sample_annotations, 'pascal_voc')
    print(f"Pascal VOC format: {len(voc_annotations)} annotations")

def demo_parallel_processing():
    """Demonstrate parallel annotation validation"""
    print("\n" + "=" * 60)
    print("DEMONSTRATING PARALLEL PROCESSING")
    print("=" * 60)
    
    # Create sample annotations for validation
    sample_annotations = [
        {"id": i, "type": "polygon", "coordinates": [[0, 0], [1, 0], [1, 1], [0, 1]]}
        for i in range(20)
    ]
    
    print(f"\nValidating {len(sample_annotations)} annotations in parallel...")
    validation_results = parallel_annotation_validation(sample_annotations, num_processes=4)
    
    valid_count = sum(1 for result in validation_results if result['valid'])
    print(f"Validation complete: {valid_count}/{len(validation_results)} annotations valid")

def demo_batch_processing():
    """Demonstrate batch processing capabilities"""
    print("\n" + "=" * 60)
    print("DEMONSTRATING BATCH PROCESSING")
    print("=" * 60)
    
    # Create sample data
    sample_data = [{"id": i, "value": i * 2} for i in range(1000)]
    
    def process_item(item):
        """Simulate processing an individual item"""
        # Simulate some computation
        processed_item = {
            "id": item["id"],
            "processed_value": item["value"] ** 2,
            "status": "processed"
        }
        return processed_item
    
    batch_processor = BatchProcessor(batch_size=100)
    
    print(f"Processing {len(sample_data)} items in batches...")
    results = batch_processor.process_in_batches(sample_data, process_item)
    
    print(f"Processed {len(results)} items in batches of 100")
    print(f"First few results: {results[:3]}")

def main():
    """Main function to run all demonstrations"""
    print("SATELLITE IMAGE ANNOTATION PERFORMANCE OPTIMIZATION DEMO")
    print("=" * 60)
    
    # Show optimization suggestions
    print("\nPERFORMANCE OPTIMIZATION SUGGESTIONS:")
    print("-" * 40)
    suggestions = get_optimization_suggestions()
    for i, suggestion in enumerate(suggestions, 1):
        print(f"{i:2d}. {suggestion}")
    
    # Run demonstrations
    demo_basic_optimizations()
    demo_geojson_processing()
    demo_format_conversions()
    demo_parallel_processing()
    demo_batch_processing()
    
    print("\n" + "=" * 60)
    print("ALL DEMONSTRATIONS COMPLETE")
    print("These optimizations can significantly improve performance in real-world")
    print("satellite image annotation workflows, especially when dealing with")
    print("large datasets and computationally intensive operations.")
    print("=" * 60)

if __name__ == "__main__":
    main()