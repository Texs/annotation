# Performance Optimization for Satellite Image Annotation

This module provides optimized functions and utilities for improving performance in satellite image annotation workflows.

## Features

- **Batch Processing**: Efficiently process multiple images or annotations simultaneously
- **Memory Management**: Techniques to handle large files without exceeding memory limits
- **Parallel Processing**: Utilize multiple CPU cores for faster processing
- **Format Conversion**: Optimized conversion between annotation formats (COCO, YOLO, Pascal VOC)
- **Caching**: Reduce redundant processing with intelligent caching
- **GeoTIFF Optimization**: Specialized handling for large geospatial files

## Installation

```bash
pip install opencv-python numpy psutil rasterio
```

## Usage Examples

### Basic Optimization

```python
from performance_optimization import SatelliteImageOptimizer

# Initialize the optimizer
optimizer = SatelliteImageOptimizer()

# Process a batch of images
image_paths = ['image1.tif', 'image2.tif', 'image3.tif']
resized_images = optimizer.batch_resize(image_paths, target_size=(512, 512))
```

### Memory-Efficient GeoJSON Processing

```python
from performance_optimization import SatelliteImageOptimizer

optimizer = SatelliteImageOptimizer()

# Process large GeoJSON files in chunks to avoid memory issues
large_geojson_data = [...]  # Large list of features
processed_data = optimizer.memory_efficient_geojson_processing(large_geojson_data)
```

### Format Conversion

```python
from performance_optimization import SatelliteImageOptimizer

optimizer = SatelliteImageOptimizer()

annotations = [...]  # List of annotations
coco_annotations = optimizer.fast_format_conversion(annotations, 'coco')
yolo_annotations = optimizer.fast_format_conversion(annotations, 'yolo')
```

### Parallel Annotation Validation

```python
from performance_optimization import parallel_annotation_validation

annotations = [...]  # List of annotations to validate
validation_results = parallel_annotation_validation(annotations, num_processes=4)
```

### Optimized GeoTIFF Reading

```python
from performance_optimization import optimize_geotiff_reading

# Read only a specific window/region of interest
data = optimize_geotiff_reading('large_image.tif', window=(0, 0, 1000, 1000))

# Or read the whole image with downsampling to save memory
full_data = optimize_geotiff_reading('large_image.tif')
```

## Performance Tips

1. **Use Batch Processing**: Process images in batches rather than individually to reduce overhead
2. **Leverage Caching**: The module caches expensive operations when possible
3. **Monitor Memory Usage**: Use `optimize_memory_usage()` to track and manage memory consumption
4. **Choose Appropriate Workers**: Adjust the number of workers based on your system capabilities
5. **Process in Chunks**: For large datasets, process data in smaller chunks to prevent memory overflow

## Key Optimizations Included

- **Thread Pool Execution**: For I/O-bound operations
- **Process Pool Execution**: For CPU-intensive operations
- **LRU Caching**: To avoid repeating expensive computations
- **Garbage Collection**: Strategic cleanup to manage memory
- **Vectorized Operations**: Using NumPy for mathematical operations
- **Memory Mapping**: For efficient handling of large files

## Common Use Cases

- Converting annotation formats for different ML frameworks
- Preprocessing large satellite image datasets
- Validating annotation quality at scale
- Managing memory during annotation processing
- Speeding up repetitive image operations

The module is designed to be integrated into existing annotation pipelines with minimal changes while providing substantial performance improvements.