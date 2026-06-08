# Pi Calculator

A Python program that calculates pi (π) to arbitrary precision using the `mpmath` library. Perfect for educational purposes and performance testing.

## Features

- 🎯 Calculate pi to 1K, 10K, 100K, 1M, or 5M decimal places
- ⚡ Accurate performance timing with nanosecond precision
- 🎨 Clean, formatted output with line wrapping
- 🔢 Arbitrary precision arithmetic—no practical limits on digit count
- 🛡️ Error handling and user-friendly interface

## Requirements

- Python 3.7+
- `mpmath` library (for arbitrary precision arithmetic)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/joedifrancesco-collab/Pie.git
cd Pie
```

2. Create a virtual environment (recommended):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:
```bash
pip install mpmath
```

## Usage

Run the program:
```powershell
python calculate_pi.py
```

The program will prompt you to select the number of decimal places:
```
Select the number of decimal places for pi calculation:
  1. 1,000 decimal places
  2. 10,000 decimal places
  3. 100,000 decimal places
  4. 1,000,000 decimal places
  5. 5,000,000 decimal places

Enter your choice (1-5):
```

After you select an option, the program will calculate pi and display it with timing information.

## Performance Notes

Computation time varies by precision level and system hardware:

- **1,000 places**: ~0.00006 seconds
- **10,000 places**: ~0.001 seconds
- **100,000 places**: ~0.1 seconds
- **1,000,000 places**: ~14 seconds
- **5,000,000 places**: Several minutes

The calculation time grows non-linearly due to the complexity of arbitrary precision arithmetic.

## How It Works

The program uses the `mpmath` library to:
1. Set the desired precision level
2. Calculate pi using high-precision arithmetic
3. Convert the result to a string format
4. Display it with line wrapping for readability

## Limitations & Constraints

- **RAM**: Calculating millions of digits requires gigabytes of RAM
- **CPU**: Larger calculations are CPU-intensive
- **Algorithms**: Uses mpmath's internal pi calculation algorithm (very efficient, ~14 digits per term)
- **Output**: Very large precision levels will take time to display and may slow down your terminal

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

Created for educational purposes and performance testing of arbitrary precision arithmetic.