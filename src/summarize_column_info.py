import pandas as pd

def summarize_column_info(data_frame):
    """
    Summarize the data type and non-missing count of each
    column in a pandas DataFrame.

    Parameters
    ----------
    data_frame : pandas. DataFrame
        The input DataFrame to summarize.

    Returns
    -------
    pandas.DataFrame
        A DataFrame with one row per input column and two columns: 
        - data_type: the data type of each column
        - non_null_count: the number of non-missing values.

    Raises
    ------
    TypeError
        If data_frame is not a pandas DataFrame.
    
    """

    if not isinstance(data_frame, pd.DataFrame):
        raise TypeError("data_frame must be a pandas DataFrame.")

    return pd.DataFrame({
        "data_type": data_frame.dtypes,
        "non_null_count": data_frame.count()
    })