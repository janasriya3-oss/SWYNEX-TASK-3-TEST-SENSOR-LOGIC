# TASK 3 – TEST SENSOR LOGIC

### Embedded Systems Internship | SWYNEX | Curriculum V2

---

# 1. Introduction

Test Sensor Logic is a Python-based project developed as part of Task 3 of the SWYNEX Embedded Systems Internship.

In embedded systems, sensors are widely used to collect information from the surrounding environment and electronic systems. These sensors generate readings that need to be processed and checked to ensure that the received data is valid and suitable for further operations.

The main purpose of this project is to understand and implement basic sensor data validation and threshold comparison logic using Python.

The project uses a fictional practice dataset containing 24 sensor records. Python and the Pandas library are used to read, process, and generate structured output from the supplied data.

This project also introduces basic software testing concepts by documenting different validation scenarios, including normal input, missing input, and out-of-range values.

# 2. Project Overview

The project focuses on processing simulated sensor readings and comparing each sensor value against its corresponding threshold.

Each input record contains information such as:

- Sample ID
- Timestamp
- Sensor Type
- Sensor Value
- Threshold
- Status

The Python program reads the supplied CSV dataset, processes the sensor values, and determines whether each value is above its threshold or within the threshold.

A new output CSV file is generated without modifying the original input dataset.

The project also includes a separate validation results file to document the expected and observed results of three test scenarios.

# 3. Project Objectives

The major objectives of this project are:

1. To understand basic sensor data processing.
2. To read and process structured sensor data using Python.
3. To identify missing or empty input values.
4. To understand how threshold-based sensor logic works.
5. To identify values outside a defined testing range.
6. To perform basic validation testing.
7. To compare expected and observed test results.
8. To generate a separate output file for processed data.
9. To maintain the original input data without modification.
10. To document the complete testing process and results.

# 4. Technologies and Tools Used

The following technologies and tools were used in this project.

| Technology      | Purpose                                   |
| --------------- | ----------------------------------------- |
| Python 3        | Implementing sensor processing logic      |
| Pandas          | Reading and processing CSV data           |
| CSV             | Storing input and output sensor records   |
| JSON            | Providing mock sensor input data          |
| Command Prompt  | Executing the Python program              |
| Microsoft Excel | Viewing and verifying CSV results         |
| GitHub          | Project documentation and version hosting |

## 4.1 Python

Python is the primary programming language used in this project.

It is used to read the sensor dataset, perform basic validation checks, compare sensor readings with their thresholds, and generate the processed output.

## 4.2 Pandas

Pandas is a Python library used for data manipulation and analysis.

In this project, Pandas is used to:

- Read the input CSV file.
- Access individual sensor records.
- Process numerical values.
- Add a new output column.
- Export the processed data into another CSV file.

# 5. Dataset Description

The project uses the supplied `practice-data.csv` file.

The dataset contains 24 fictional sensor records with six fields.

### Input Dataset Fields

| Field     | Description                                |
| --------- | ------------------------------------------ |
| sample_id | Unique identifier for each sensor sample   |
| timestamp | Date and time when the sample was recorded |
| sensor    | Type of sensor                             |
| value     | Recorded sensor value                      |
| threshold | Reference value used for comparison        |
| status    | Current sample status                      |

### Sensor Categories

The supplied practice dataset includes three sensor categories:

- Voltage
- Current
- Temperature

The values are synthetic practice values and do not represent actual hardware measurements.

# 6. Project Workflow

The project follows a simple data-processing workflow.

### Step 1 – Input Data Collection

The supplied `practice-data.csv` file is used as the primary input dataset.

It contains 24 sensor records.

### Step 2 – Data Reading

The Python program uses the Pandas library to load the CSV dataset into a DataFrame.

```python
import pandas as pd

INPUT = "practice-data.csv"

df = pd.read_csv(INPUT)
```

### Step 3 – Data Validation

The program checks whether the required fields are available and whether the numerical sensor values and thresholds are valid.

The generic testing range used in the script is 0 to 100.

Values outside this range are identified as validation errors.

### Step 4 – Threshold Comparison

Each sensor reading is compared with its corresponding threshold.

The program determines whether the sensor value is above the threshold or within the threshold.

### Step 5 – Output Generation

After processing, a new column called `logic_result` is added to the DataFrame.

The processed data is saved in a separate CSV file named:

`task3-working-output.csv`

The original dataset remains unchanged.

### Step 6 – Test Result Documentation

Three validation scenarios are documented in:

`task3-validation-results.csv`

The file contains the expected result, observed result, pass/fail status, and evidence for each test case.

# 7. Sensor Threshold Logic

Threshold comparison is one of the main operations in this project.

A threshold is a reference value against which a sensor reading is compared.

The project uses the following comparison rule:

- If the sensor value is greater than the threshold, the result is `ABOVE_THRESHOLD`.
- If the sensor value is less than or equal to the threshold, the result is `WITHIN_THRESHOLD`.

### Python Implementation

```python
df["logic_result"] = df.apply(
    lambda r: "ABOVE_THRESHOLD"
    if r["value"] > r["threshold"]
    else "WITHIN_THRESHOLD",
    axis=1
)
```

### Example Results

| Sensor Value | Threshold | Logic Result     |
| -----------: | --------: | ---------------- |
|           80 |        60 | ABOVE_THRESHOLD  |
|           42 |        60 | WITHIN_THRESHOLD |
|           50 |        50 | WITHIN_THRESHOLD |
|           75 |        50 | ABOVE_THRESHOLD  |
|           25 |        40 | WITHIN_THRESHOLD |

These examples demonstrate how the threshold comparison works.

# 8. Data Validation and Testing

Testing is an important part of the project because input data must be checked before it is processed.

The project documents three basic validation scenarios.

## Test Case 1 – Normal Input (T01)

**Objective:** Verify that a valid sensor record can be processed correctly.

Input Example:

- Sensor Value: 42
- Threshold: 60
- Sensor: Voltage

Expected Result:

The input should pass the documented validation checks, and the threshold result should be `WITHIN_THRESHOLD`.

Observed Result:

The supplied sample was processed without a validation error.

Status: PASS

## Test Case 2 – Missing or Empty Input (T02)

**Objective:** Check the behavior when no sensor records are supplied.

Expected Result:

The empty-input condition should be identified, and the system should not create artificial sensor records.

Observed Result:

An empty-input scenario is documented separately in the validation results file.

Status: PASS

## Test Case 3 – Constraint Violation (T03)

**Objective:** Identify sensor values outside the generic testing range.

Input Example:

- Sensor Value: 125
- Testing Range: 0–100

Expected Result:

The value should be identified as outside the documented testing range.

Observed Result:

The synthetic test scenario is recorded as an out-of-range validation error in the validation results file.

Status: PASS

**Note:** The three test cases are documented in the supplied validation results file. T02 and T03 are separate test scenarios, not automatically executed by the main Python script.

# 9. Output File Description

The project generates a separate processed output file.

### Output File

`task3-working-output.csv`

The output contains the original six fields and one additional field called `logic_result`.

### Additional Output Column

| Column       | Description                              |
| ------------ | ---------------------------------------- |
| logic_result | Displays the threshold comparison result |

Possible values:

- ABOVE_THRESHOLD
- WITHIN_THRESHOLD

The output file allows users to understand the threshold comparison result for each sample.

# 10. Project Folder Structure

The repository contains the following files:

```text
TASK-3-TEST-SENSOR-LOGIC/
│
├── practice-data.csv
│
├── data-dictionary.csv
│
├── mock-input.json
│
├── task3_test_sensor_logic.py
│
├── task3-working-output.csv
│
├── task3-validation-results.csv
│
└── README.md
```

### File Descriptions

| File                         | Purpose                            |
| ---------------------------- | ---------------------------------- |
| practice-data.csv            | Original sensor practice dataset   |
| data-dictionary.csv          | Description of dataset fields      |
| mock-input.json              | JSON representation of mock input  |
| task3_test_sensor_logic.py   | Python processing script           |
| task3-working-output.csv     | Processed sensor data              |
| task3-validation-results.csv | Documented validation test results |
| README.md                    | Project documentation              |

# 11. Installation and Execution

Follow the steps below to execute the project on a local computer.

### Prerequisites

- Python 3 installed.
- Pandas library installed.
- All project files available in the same folder.

### Step 1 – Install Pandas

Open Command Prompt and execute:

```bash
pip install pandas
```

### Step 2 – Open the Project Folder

Navigate to the directory containing the project files.

### Step 3 – Execute the Python Program

Run the following command:

```bash
python task3_test_sensor_logic.py
```

### Step 4 – Verify the Output

After successful execution, the program generates:

```text
task3-working-output.csv
```

Open the output file using Microsoft Excel or another CSV viewer to inspect the processed records.

# 12. Execution Results

The Python program was executed successfully using the supplied practice dataset.

### Terminal Output

```text
Loaded 24 records.
Validation errors: None in supplied dataset.
Saved working output to task3-working-output.csv
```

### Execution Summary

| Parameter                  | Result     |
| -------------------------- | ---------- |
| Input Records              | 24         |
| Dataset Loading            | Successful |
| Validation Errors Reported | 0          |
| Output Generation          | Successful |
| Documented Test Cases      | 3          |
| Recorded Test Status       | 3 PASS     |

The execution confirms that the supplied dataset was loaded and the working output file was generated successfully.

The three documented validation cases are maintained separately in the validation results CSV.

# 13. Assumptions and Limitations

The following assumptions and limitations apply to this project:

1. The supplied sensor dataset contains fictional practice values.
2. The data dictionary does not specify actual engineering units or physical sensor limits.
3. A generic range of 0 to 100 is used as a testing assumption.
4. The generic range is not an actual hardware specification.
5. The threshold comparison is a basic demonstration of sensor logic.
6. Empty-input and synthetic out-of-range scenarios are documented separately.
7. The main execution script does not automatically execute all three documented test cases.
8. The project does not connect to real sensors or microcontrollers.
9. The results are intended for educational and practice purposes.

# 14. Learning Outcomes

Through this project, the following concepts were explored:

- Basic embedded systems concepts.
- Sensor data representation.
- Python programming fundamentals.
- CSV file handling.
- Data processing using Pandas.
- Required-field and numerical validation.
- Threshold-based comparison logic.
- Basic software testing concepts.
- Expected versus observed result comparison.
- Technical documentation using Markdown.
- Project organization and GitHub repository management.

# 15. Future Improvements

The project can be extended with additional functionality in the future.

Possible improvements include:

- Automating all validation test cases using Python.
- Adding sensor-specific validation ranges based on actual specifications.
- Implementing more detailed error reporting.
- Validating timestamp formats.
- Adding automated unit tests using Python's unittest or pytest.
- Integrating real sensor data from a microcontroller.
- Creating visual graphs for sensor readings.
- Generating automated test reports.

These enhancements can make the project more comprehensive and closer to a practical embedded systems testing workflow.

# 16. Conclusion

The Test Sensor Logic project demonstrates a basic approach to processing and validating simulated sensor data using Python and Pandas.

The project covers CSV data reading, numerical validation, threshold comparison, output generation, and documentation of different testing scenarios.

It also provides practical exposure to organizing input data, maintaining separate output files, and recording expected and observed test results.

Overall, this project helped strengthen foundational knowledge in Python programming, sensor data processing, embedded systems concepts, and basic software testing.

---

## Project Information

**Project Name:** Task 3 – Test Sensor Logic

**Internship:** SWYNEX Embedded Systems Internship

**Curriculum:** V2

**Domain:** Embedded Systems

**Programming Language:** Python

**Library:** Pandas

**Project Type:** Educational Practice Project

**Repository:** TASK-3-TEST-SENSOR-LOGIC

---
