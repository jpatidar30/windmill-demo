# summary: Main analysis script
# description: Combines math operations and data processing
# requirements:
# numpy==1.24.0
# pandas==2.0.0

# Import from local modules
from u.your_username.utils.math_operations import calculate_mean, calculate_std, matrix_multiply
from u.your_username.data_processor import create_dataframe, get_summary_stats, filter_data

# Import external libraries
import json
from datetime import datetime

def main(
    sales_data: dict = {
        "product": ["A", "B", "C", "D", "E"],
        "revenue": [1000, 1500, 1200, 1800, 1600],
        "units": [10, 15, 12, 18, 16]
    },
    threshold: float = 1300.0
):
    """
    Main analysis function that combines utilities
    
    Args:
        sales_data: Dictionary containing product sales information
        threshold: Revenue threshold for filtering
    
    Returns:
        dict: Analysis results
    """
    
    # Use data_processor functions
    print("📊 Creating DataFrame and getting summary stats...")
    summary = get_summary_stats(sales_data)
    
    # Filter data using imported function
    filtered = filter_data(sales_data, "revenue", threshold)
    
    # Use math_operations functions
    print("🔢 Calculating statistics...")
    revenues = sales_data["revenue"]
    mean_revenue = calculate_mean(revenues)
    std_revenue = calculate_std(revenues)
    
    # Matrix operations example
    print("🧮 Performing matrix operations...")
    matrix_a = [[1, 2], [3, 4]]
    matrix_b = [[5, 6], [7, 8]]
    matrix_result = matrix_multiply(matrix_a, matrix_b)
    
    # Prepare results
    results = {
        "timestamp": datetime.now().isoformat(),
        "statistics": {
            "mean_revenue": mean_revenue,
            "std_revenue": std_revenue,
            "summary": summary
        },
        "filtered_products": {
            "threshold": threshold,
            "products": filtered
        },
        "matrix_multiplication": {
            "matrix_a": matrix_a,
            "matrix_b": matrix_b,
            "result": matrix_result
        }
    }
    
    print("✅ Analysis complete!")
    print(json.dumps(results, indent=2))
    
    return results
