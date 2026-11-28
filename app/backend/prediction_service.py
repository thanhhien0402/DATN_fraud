
import math
import logging

from app.backend.preprocessing import preprocess_transaction
from app.backend.explanation_service import explain_transaction


logger = logging.getLogger(__name__)


def predict_transaction(
    transaction,
    model,
    encoder,
    model_features,
    threshold,
    include_explanation=False
):
    # Tiền xử lý dữ liệu
    X = preprocess_transaction(
        transaction,
        encoder,
        model_features
    )

    # Dự đoán xác suất gian lận
    fraud_probability = float(
        model.predict_proba(X)[0][1]
    )

    # Xác định nhãn dự đoán
    predicted_label = int(
        fraud_probability >= threshold
    )

    explanation = None

    # Chỉ tính SHAP khi được yêu cầu
    if include_explanation:
        try:
            explanation = explain_transaction(
                transaction,
                model,
                X
            )

            # Kiểm tra tính nhất quán của xác suất
            if not math.isclose(
                fraud_probability,
                explanation["explained_probability"],
                rel_tol=0,
                abs_tol=1e-5
            ):
                raise ValueError(
                    "TreeSHAP probability mismatch"
                )

            # Kiểm tra điểm đầu ra của mô hình
            raw_margin = float(
                model.predict(X, output_margin=True)[0]
            )

            if not math.isclose(
                raw_margin,
                explanation["raw_score"],
                rel_tol=1e-5,
                abs_tol=1e-4
            ):
                raise ValueError(
                    "TreeSHAP raw score mismatch"
                )

        except Exception:
            logger.exception(
                "Cannot generate TreeSHAP explanation"
            )
            explanation = None

    return {
        "fraud_probability": fraud_probability,
        "predicted_label": predicted_label,
        "threshold": threshold,
        "explanation": explanation
    }
