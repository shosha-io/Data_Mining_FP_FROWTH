# FP-Growth Algorithm – Data Mining Project

## Project Overview

This project implements the **FP-Growth (Frequent Pattern Growth) Algorithm** using Python to discover frequent itemsets from transactional datasets and generate association rules.

The system reads transaction data from an Excel file, constructs an FP-Tree, mines frequent itemsets based on a user-defined minimum support, and generates association rules using minimum confidence.

It also calculates the Lift value to evaluate the strength of the generated associations.

## Team Members

| No. | Student Name | Seat Number |
|---|---|---|
| 1 | Ahmed Sameh Hassan Ahmed Mohamed Shousha | 20241700031 |
| 2 | Ahmed Amr Ahmed Abdelhalim | Not Provided |
| 3 | Adham Haitham Nabil | 20241700098 |
| 4 | Anas Samy Mohamed Soliman | 20241700147 |
| 5 | Ahmed Sherif Mansour | 20241700036 |

## Project Structure

The project consists of five main Python modules:

### 1. `readFromExcell.py`
Responsible for reading transactional data from an Excel file using the OpenPyXL library.

- Loads the Excel workbook.
- Identifies the `TiD` and `items` columns.
- Extracts transactions.
- Processes items into sets.
- Validates transaction data.

### 2. `fp_tree.py`
Responsible for constructing and managing the FP-Tree.

- Defines the FPNode class.
- Identifies frequent items.
- Builds the FP-Tree.
- Maintains the Header Table and Node Links.
- Prints the FP-Tree structure.

### 3. `fpGrowth.py`
Implements the FP-Growth mining algorithm.

- Generates conditional pattern bases.
- Constructs conditional FP-Trees.
- Recursively mines frequent itemsets.
- Organizes frequent itemsets into levels (L1, L2, ..., Lk).

### 4. `association_rules.py`
Responsible for generating and evaluating association rules.

- Generates all possible association rules.
- Calculates Support.
- Calculates Confidence.
- Calculates Lift.
- Filters strong association rules based on minimum confidence.

### 5. `main.py`
The main execution module that connects all project components.

- Accepts minimum support and confidence percentages.
- Reads transactions from the Excel file.
- Executes the FP-Growth algorithm.
- Displays the FP-Tree and Header Table.
- Prints frequent itemsets and association rules.
- Displays project statistics.

## Technologies Used

- Python
- OpenPyXL
- Excel (.xlsx)
- FP-Growth Algorithm
- Association Rule Mining

## Requirements

Install the required Python library:

```bash
pip install openpyxl
```

## Input Dataset

The project reads transactional data from:

`dataminingtest.xlsx`

The Excel file must contain the following columns:

| TiD | items |
|---|---|
| T1 | M,O,N,K,E,Y |
| T2 | M,O,N,K,E,Y |
| T3 | M,O,N,K,E,Y |

Each transaction contains a transaction ID and a comma-separated list of items.

## How to Run

1. Make sure Python is installed.
2. Install OpenPyXL.
3. Place `dataminingtest.xlsx` in the project directory.
4. Run the main module:

```bash
python main.py
```

5. Enter the minimum support percentage.
6. Enter the minimum confidence percentage.

## Output

The program displays:

- Number of transactions.
- FP-Tree structure.
- Header Table and Node Links.
- Frequent Itemsets (L1, L2, ..., Lk).
- All Association Rules.
- Strong Association Rules.
- Support, Confidence, and Lift values.
- Total number of frequent itemsets and generated rules.

## Conclusion

This project demonstrates the implementation of the FP-Growth algorithm from scratch and its application in frequent pattern mining and association rule discovery. It provides a complete workflow from reading transactional data to extracting meaningful patterns and evaluating relationships between items.
