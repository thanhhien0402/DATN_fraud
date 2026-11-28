
import numpy as np
import xgboost as xgb


FEATURE_LABELS = {
    "step": "Thời điểm giao dịch",
    "amount": "Số tiền giao dịch",
    "age": "Nhóm tuổi",
    "gender": "Giới tính",
    "merchant": "Đơn vị giao dịch",
    "category": "Danh mục giao dịch"
}


def explain_transaction(transaction, model, X):
    # 1. Lấy Booster từ mô hình XGBoost
    booster = model.get_booster()

    # 2. Chuyển dữ liệu sang DMatrix
    dmatrix = xgb.DMatrix(X)

    # Sử dụng cùng số cây với mô hình dự đoán
    best_iteration = getattr(model, "best_iteration", None)

    iteration_range = (
        (0, best_iteration + 1)
        if best_iteration is not None
        else (0, 0)
    )

    # 3. Tính giá trị TreeSHAP
    contributions = booster.predict(
        dmatrix,
        pred_contribs=True,
        approx_contribs=False,
        iteration_range=iteration_range
    )[0]

    # Phần tử cuối cùng là giá trị cơ sở
    base_value = float(contributions[-1])

    # Các phần tử còn lại là giá trị SHAP
    shap_values = contributions[:-1]

    feature_names = list(X.columns)

    # 4. Tổng hợp SHAP theo 6 đặc trưng ban đầu
    grouped_shap = {
        feature: 0.0
        for feature in FEATURE_LABELS
    }

    for feature_name, shap_value in zip(
        feature_names,
        shap_values
    ):
        feature_name = str(feature_name)

        for original_feature in FEATURE_LABELS:
            if (
                feature_name == original_feature
                or feature_name.startswith(
                    original_feature + "_"
                )
            ):
                grouped_shap[original_feature] += float(
                    shap_value
                )
                break
        else:
            raise ValueError(
                f"Unknown feature: {feature_name}"
            )

    # 5. Xác định chiều hướng ảnh hưởng
    explanations = []

    for feature, shap_value in grouped_shap.items():
        if shap_value > 0:
            direction = "increase"
        elif shap_value < 0:
            direction = "decrease"
        else:
            direction = "neutral"

        explanations.append({
            "feature": feature,
            "feature_label": FEATURE_LABELS[feature],
            "feature_value": transaction.get(feature),
            "shap_value": float(shap_value),
            "direction": direction
        })

    # 6. Sắp xếp theo mức độ ảnh hưởng
    explanations.sort(
        key=lambda item: abs(item["shap_value"]),
        reverse=True
    )

    # 7. Tính điểm dự đoán từ giá trị SHAP
    raw_score = base_value + sum(grouped_shap.values())

    probability = float(
        np.exp(-np.logaddexp(0, -raw_score))
    )

    # 8. Trả về kết quả giải thích
    return {
        "method": "TreeSHAP",
        "base_value": base_value,
        "raw_score": float(raw_score),
        "explained_probability": probability,
        "features": explanations
    }
