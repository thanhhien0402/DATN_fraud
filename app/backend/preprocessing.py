
import pandas as pd


def validate_transaction(transaction, encoder):
    categorical_columns = ["age", "gender", "merchant", "category"]

    encoder_columns = list(encoder.feature_names_in_)

    for column in categorical_columns:
        column_index = encoder_columns.index(column)

        valid_values = {
            str(value).strip("'")
            for value in encoder.categories_[column_index]
        }

        input_value = str(
            transaction.get(column, "")
        ).strip().strip("'")

        if input_value not in valid_values:
            raise ValueError(
                f"Giá trị không hợp lệ tại trường {column}: {input_value}"
            )


def preprocess_transaction(transaction, encoder, model_features):
    input_df = pd.DataFrame([transaction])

    categorical_columns = ["age", "gender", "merchant", "category"]

    for column in categorical_columns:
        input_df[column] = input_df[column].apply(
            lambda value: "'" + str(value).strip().strip("'") + "'"
        )

    encoded_array = encoder.transform(
        input_df[categorical_columns]
    )

    encoded_df = pd.DataFrame(
        encoded_array,
        columns=encoder.get_feature_names_out()
    )

    result = pd.concat(
        [
            input_df[["step", "amount"]].reset_index(drop=True),
            encoded_df.reset_index(drop=True)
        ],
        axis=1
    )

    result = result.reindex(columns=model_features)

    return result
