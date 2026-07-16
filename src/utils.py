"""
Purpose:
- Contains reusable helper functions for Task 5.
- Provides common validation, file handling,
  output handling, and edge-case management.

Used by:
- data_loader.py
- preprocess.py
- marketplace.py
- company_portal.py
- student_portal.py
- evaluate.py

"""

# Import operating system functions for file and directory handling
import os

# Import pandas for dataframe validation and processing
import pandas as pd



def check_file_exists(filepath):
    """
    Check whether a file exists.

    Parameters:
        filepath (str): File path

    Returns:
        bool: True if file exists else False
    """

    try:

        # Check whether the given path exists
        if not os.path.exists(filepath):

            # Raise error if file is missing
            raise FileNotFoundError(
                f"File not found: {filepath}"
            )

        # Return True when file is available
        return True


    except FileNotFoundError as e:

        # Handle missing file error
        print(f"[FILE ERROR] {e}")

        return False


    except Exception as e:

        # Handle unexpected errors
        print(
            f"[ERROR] Unexpected error while checking file: {e}"
        )

        return False





def validate_dataframe(df, required_columns=None):
    """
    Validate dataframe before processing.

    Checks:
    - Dataframe is not None
    - Dataframe type
    - Empty dataframe
    - Required columns
    """

    try:

        # Check whether dataframe object exists
        if df is None:
            raise ValueError(
                "Dataframe is None"
            )


        # Ensure input is a pandas dataframe
        if not isinstance(df, pd.DataFrame):
            raise TypeError(
                "Input is not a pandas dataframe"
            )


        # Prevent processing of empty datasets
        if df.empty:
            raise ValueError(
                "Dataframe is empty"
            )


        # Validate required columns if provided
        if required_columns:

            # Find columns missing from dataframe
            missing_columns = (
                set(required_columns)
                - set(df.columns)
            )


            # Raise error when required columns are unavailable
            if missing_columns:
                raise ValueError(
                    f"Missing columns: {missing_columns}"
                )


        # Return True when dataframe validation succeeds
        return True


    except Exception as e:

        # Handle validation failures
        print(
            f"[VALIDATION ERROR] {e}"
        )

        return False





def safe_create_directory(directory):
    """
    Create directory safely.

    Handles:
    - Existing folders
    - Invalid directory paths
    """

    try:

        # Create directory only if path is provided
        if directory:

            # exist_ok avoids error if folder already exists
            os.makedirs(
                directory,
                exist_ok=True
            )


        # Return success status
        return True


    except Exception as e:

        # Handle directory creation errors
        print(
            f"[DIRECTORY ERROR] {e}"
        )

        return False


def safe_save_csv(df, filepath):
    """
    Save dataframe into CSV safely.

    Handles:
    - Empty dataframe
    - Missing output folders
    - File writing errors
    """

    try:

        # Prevent saving invalid dataframe objects
        if df is None:
            raise ValueError(
                "Cannot save None dataframe"
            )


        # Avoid creating empty output files
        if df.empty:
            raise ValueError(
                "Cannot save empty dataframe"
            )


        # Extract folder path from output file path
        directory = os.path.dirname(filepath)


        # Create output directory if it does not exist
        safe_create_directory(
            directory
        )


        # Save dataframe without pandas index column
        df.to_csv(
            filepath,
            index=False
        )


        # Return success after saving
        return True


    except Exception as e:

        # Handle file saving errors
        print(
            f"[SAVE ERROR] {e}"
        )

        return False



def get_top_records(df, score_column, top_n=5):
    """
    Return top ranked records.

    Used for:
    - Job ranking
    - Candidate ranking
    """

    try:

        # Return empty dataframe if input is invalid
        if df is None or df.empty:
            return pd.DataFrame()


        # Check whether ranking column exists
        if score_column not in df.columns:

            raise ValueError(
                f"{score_column} column missing"
            )


        # Sort records based on score in descending order
        result = df.sort_values(
            by=score_column,
            ascending=False
        )


        # Return only required number of top records
        return result.head(top_n)


    except Exception as e:

        # Handle sorting errors
        print(
            f"[SORT ERROR] {e}"
        )

        return pd.DataFrame()


def validate_id(identifier, expected_prefix=None):
    """
    Validate student/job identifiers.

    Examples:
        Student ID -> S0001
        Job ID     -> J001
    """

    try:

        # Reject missing IDs
        if identifier is None:
            return False


        # Convert ID into string and remove extra spaces
        identifier = str(identifier).strip()


        # Reject empty IDs
        if identifier == "":
            return False


        # Validate prefix if provided
        if expected_prefix:

            return identifier.startswith(
                expected_prefix
            )


        # Return True for valid ID format
        return True


    except Exception as e:

        # Handle ID validation errors
        print(
            f"[ID ERROR] {e}"
        )

        return False


def handle_missing_values(df):
    """
    Handle missing values in dataframe.

    Strategy:
    - Fill text columns with Unknown
    - Remove completely empty rows
    """

    try:

        # Return None if dataframe is unavailable
        if df is None:
            return None


        # Create copy to avoid modifying original dataframe
        df = df.copy()


        # Find text columns and replace missing values
        for column in df.select_dtypes(
            include="object"
        ).columns:

            df[column] = df[column].fillna(
                "Unknown"
            )


        # Remove rows where every value is missing
        df = df.dropna(
            how="all"
        )


        # Return cleaned dataframe
        return df


    except Exception as e:

        # Handle missing value processing errors
        print(
            f"[MISSING VALUE ERROR] {e}"
        )

        return df