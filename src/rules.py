def not_null(df, column):
    return df[df[column].isnull()]

def positive(df, column):
    return df[df[column] <= 0]

def no_duplicate(df, column):
    return df[df.duplicated(column, keep=False)]

RULE_MAP = {
    "not_null": not_null,
    "positive": positive,
    "no_duplicate": no_duplicate
}