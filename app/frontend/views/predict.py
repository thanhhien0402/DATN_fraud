import html
import math

import streamlit as st

from api.transactions import predict_transaction, get_merchants


# =========================================================
# DESIGN TOKENS — đồng bộ với app.py (Modern Blue)
# =========================================================
INK = "#172B4D"
MUTED = "#526581"
LINE = "#E1E8F3"
ACCENT = "#1967D2"
ACCENT_SOFT = "#EAF2FF"
FRAUD = "#E34D65"
FRAUD_DEEP = "#C93450"
FRAUD_SOFT = "#FFF1F3"
SAFE = "#0DAD91"
SAFE_DEEP = "#078C76"
SAFE_SOFT = "#E7FAF3"

AGE_LABELS = {
    "0": "Nhóm 0 (≤ 18 tuổi)",
    "1": "Nhóm 1 (19–25 tuổi)",
    "2": "Nhóm 2 (26–35 tuổi)",
    "3": "Nhóm 3 (36–45 tuổi)",
    "4": "Nhóm 4 (46–55 tuổi)",
    "5": "Nhóm 5 (56–65 tuổi)",
    "6": "Nhóm 6 (Trên 65 tuổi)",
    "U": "Nhóm U (Không xác định)",
}

GENDER_LABELS = {
    "M": "M (Nam)",
    "F": "F (Nữ)",
    "U": "U (Không xác định)",
    "E": "E (Doanh nghiệp)",
}

CATEGORIES = [
    "es_barsandrestaurants",
    "es_contents",
    "es_fashion",
    "es_food",
    "es_health",
    "es_home",
    "es_hotelservices",
    "es_hyper",
    "es_leisure",
    "es_otherservices",
    "es_sportsandtoys",
    "es_tech",
    "es_transportation",
    "es_travel",
    "es_wellnessandbeauty",
]


CATEGORY_LABELS = {
    "es_barsandrestaurants": "es_barsandrestaurants (Quán bar và nhà hàng)",
    "es_contents": "es_contents (Nội dung và sản phẩm số)",
    "es_fashion": "es_fashion (Thời trang)",
    "es_food": "es_food (Thực phẩm)",
    "es_health": "es_health (Y tế, sức khỏe)",
    "es_home": "es_home (Đồ dùng gia đình)",
    "es_hotelservices": "es_hotelservices (Dịch vụ khách sạn)",
    "es_hyper": "es_hyper (Siêu thị)",
    "es_leisure": "es_leisure (Giải trí)",
    "es_otherservices": "es_otherservices (Các dịch vụ khác)",
    "es_sportsandtoys": "es_sportsandtoys (Thể thao và đồ chơi)",
    "es_tech": "es_tech (Công nghệ)",
    "es_transportation": "es_transportation (Vận tải, di chuyển)",
    "es_travel": "es_travel (Du lịch)",
    "es_wellnessandbeauty": "es_wellnessandbeauty (Chăm sóc sức khỏe và sắc đẹp)",
}


def _esc(value) -> str:
    return html.escape(str(value if value is not None else ""))


def _inject_css():
    st.markdown(
        f"""
        <style>
        /* ---------- Be Vietnam Pro: Predict page ---------- */
        .pd-section, .pd-caption, .pd-step, .pd-step-num,
        .pd-result, .pd-result-label, .pd-result-value, .pd-result-desc,
        .pd-kpis, .pd-kpi-label, .pd-kpi-value, .pd-kpi-sub,
        .pd-gauge, .pd-gauge-head, .pd-gauge-head b,
        .pd-track, .pd-marker, .pd-marker::after, .pd-legend,
        .pd-details, .pd-detail, .pd-detail-label, .pd-detail-value,
        .pd-detail-value code, .pd-footer {{
            font-family: Be Vietnam Pro, sans-serif !important;
        }}

        /* Streamlit form: chỉ áp dụng cho nội dung chữ, không ghi đè icon */
        [data-testid="stForm"] label p,
        [data-testid="stForm"] input,
        [data-testid="stForm"] input::placeholder,
        [data-testid="stForm"] [data-baseweb="select"] [role="combobox"],
        [data-testid="stForm"] [data-baseweb="select"] [role="option"],
        [data-testid="stForm"] button:not([data-testid="stNumberInputStepUp"]):not([data-testid="stNumberInputStepDown"]),
        [data-testid="stAlert"] p {{
            font-family: Be Vietnam Pro, sans-serif !important;
        }}

        /* ---------- 6 ô nhập nền trắng ---------- */
        [data-testid="stForm"] div[data-baseweb="select"] > div,
        [data-testid="stForm"] div[data-baseweb="input"],
        [data-testid="stForm"] div[data-baseweb="input"] > div,
        [data-testid="stForm"] input,
        [data-testid="stForm"] [data-testid="stNumberInput"] button {{
            background: #FFFFFF !important;
        }}

        [data-testid="stForm"] [data-testid="stNumberInput"] button:hover {{
            background: {ACCENT_SOFT} !important;
            color: {ACCENT} !important;
        }}

        .pd-section {{
            font-family: Be Vietnam Pro, sans-serif !important;
            color: {INK};
            font-size: 1.28rem;
            font-weight: 700;
            letter-spacing: -.01em;
            margin: .4rem 0 .15rem 0;
        }}

        .pd-caption {{
            color: {MUTED};
            font-size: .88rem;
            margin-bottom: 1rem;
        }}

        .pd-step {{
            display: flex;
            align-items: center;
            gap: 10px;
            color: {ACCENT};
            font-size: .72rem;
            font-weight: 700;
            letter-spacing: .14em;
            text-transform: uppercase;
            margin: 2px 0 12px 0;
        }}

        .pd-step-num {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 24px;
            height: 24px;
            border-radius: 7px;
            background: {ACCENT_SOFT};
            color: {ACCENT};
            font-size: .72rem;
            letter-spacing: 0;
        }}

        .pd-step {{ background: #DCEBFF; padding: 12px 16px; border-radius: 8px; color: #173B66; }}
        [data-testid="stForm"] [data-testid="stFormSubmitButton"] button {{ background: #2563B9 !important; border-color: #2563B9 !important; color: white !important; }}
        [data-testid="stForm"] [data-testid="stFormSubmitButton"] button p {{ color: white !important; }}
        [data-testid="stForm"] [data-testid="stFormSubmitButton"] button:hover {{ background: #1D4F96 !important; }}
        /* ---------- Result banner ---------- */
        .pd-result {{
            display: flex;
            align-items: center;
            gap: 20px;
            padding: 24px 26px;
            border-radius: 16px;
            border: 1px solid;
            margin: 6px 0 18px 0;
        }}

        .pd-result.fraud {{ background: {FRAUD_SOFT}; border-color: #FECDD3; }}
        .pd-result.safe  {{ background: {SAFE_SOFT};  border-color: #A7F3D0; }}

        .pd-result-icon {{
            flex: 0 0 56px;
            width: 56px;
            height: 56px;
            border-radius: 16px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #FFFFFF;
            font-size: 1.6rem;
            font-weight: 800;
        }}

        .pd-result.fraud .pd-result-icon {{
            background: {FRAUD};
            box-shadow: 0 8px 20px rgba(244,63,94,.28);
        }}

        .pd-result.safe .pd-result-icon {{
            background: {SAFE};
            box-shadow: 0 8px 20px rgba(16,185,129,.28);
        }}

        .pd-result-label {{
            font-size: .7rem;
            font-weight: 700;
            letter-spacing: .16em;
            text-transform: uppercase;
        }}

        .pd-result-value {{
            font-family: Be Vietnam Pro, sans-serif !important;
            font-size: 1.75rem;
            font-weight: 800;
            letter-spacing: -.02em;
            line-height: 1.2;
            margin: 2px 0 4px 0;
        }}

        .pd-result-desc {{
            font-size: .88rem;
            line-height: 1.6;
            opacity: .9;
        }}

        .pd-result.fraud .pd-result-label,
        .pd-result.fraud .pd-result-value,
        .pd-result.fraud .pd-result-desc {{ color: {FRAUD_DEEP}; }}

        .pd-result.safe .pd-result-label,
        .pd-result.safe .pd-result-value,
        .pd-result.safe .pd-result-desc {{ color: {SAFE_DEEP}; }}

        /* ---------- KPI cards ---------- */
        .pd-kpis {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 14px;
            margin-bottom: 22px;
        }}

        .pd-kpi {{
            background: #FFFFFF;
            border: 1px solid {LINE};
            border-top: 3px solid {ACCENT};
            border-radius: 14px;
            padding: 18px 20px;
            box-shadow: 0 1px 2px rgba(23,43,77,.03), 0 6px 20px rgba(23,43,77,.045);
        }}

        .pd-kpi.fraud {{ border-top-color: {FRAUD}; }}
        .pd-kpi.safe  {{ border-top-color: {SAFE}; }}

        .pd-kpi-label {{
            color: {MUTED};
            font-size: .7rem;
            font-weight: 700;
            letter-spacing: .12em;
            text-transform: uppercase;
        }}

        .pd-kpi-value {{
            font-family: Be Vietnam Pro, sans-serif !important;
            color: {INK};
            font-size: 1.9rem;
            font-weight: 800;
            letter-spacing: -.02em;
            margin-top: 6px;
            font-variant-numeric: tabular-nums;
        }}

        .pd-kpi-sub {{
            color: {MUTED};
            font-size: .76rem;
            margin-top: 2px;
        }}

        /* ---------- Risk gauge ---------- */
        .pd-gauge {{
            background: #FFFFFF;
            border: 1px solid {LINE};
            border-radius: 14px;
            padding: 20px 22px 16px 22px;
            box-shadow: 0 1px 2px rgba(23,43,77,.03), 0 6px 20px rgba(23,43,77,.045);
        }}

        .pd-gauge-head {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            font-size: .85rem;
            color: {MUTED};
            font-weight: 600;
        }}

        .pd-gauge-head b {{
            color: {INK};
            font-size: 1.05rem;
        }}

        .pd-track {{
            position: relative;
            height: 12px;
            background: #EDF2FA;
            border-radius: 999px;
            margin: 22px 0 10px 0;
        }}

        .pd-fill {{
            height: 12px;
            border-radius: 999px;
        }}

        .pd-marker {{
            position: absolute;
            top: -8px;
            height: 28px;
            width: 3px;
            background: {INK};
            transform: translateX(-50%);
            border-radius: 3px;
        }}

        .pd-marker::after {{
            content: "Ngưỡng";
            position: absolute;
            top: -20px;
            left: 50%;
            transform: translateX(-50%);
            font-size: .64rem;
            font-weight: 700;
            color: {INK};
            white-space: nowrap;
        }}

        .pd-legend {{
            display: flex;
            justify-content: space-between;
            font-size: .72rem;
            color: {MUTED};
        }}

        /* ---------- Detail cards ---------- */
        .pd-details {{
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 12px;
        }}

        .pd-detail {{
            background: #FFFFFF;
            border: 1px solid {LINE};
            border-radius: 12px;
            padding: 14px 16px;
        }}

        .pd-detail-label {{
            color: {MUTED};
            font-size: .68rem;
            font-weight: 700;
            letter-spacing: .1em;
            text-transform: uppercase;
        }}

        .pd-detail-value {{
            color: {INK};
            font-size: .98rem;
            font-weight: 700;
            margin-top: 5px;
            word-break: break-word;
        }}

        .pd-detail-value code {{
            background: {ACCENT_SOFT};
            color: {ACCENT};
            padding: 2px 8px;
            border-radius: 6px;
            font-size: .85rem;
        }}

        .pd-footer {{
            text-align: center;
            color: #94A3B8;
            font-size: .74rem;
            letter-spacing: .06em;
            padding: 10px;
        }}

        @media (max-width: 900px) {{
            .pd-kpis {{ grid-template-columns: 1fr; }}
            .pd-details {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
        }}



/* ===== PREDICT FORM: TYPOGRAPHY 20PX ===== */

/* Tiêu đề chính */
.pd-section {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 30px !important;
    font-weight: 700 !important;
}}

/* Mô tả */
.pd-caption {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 20px !important;
    line-height: 1.5 !important;
}}

/* Tiêu đề nhóm 01 và 02 */
.pd-step,
.pd-step .pd-step-text,
.pd-step .pd-step-num {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    letter-spacing: 0 !important;
    line-height: 1.4 !important;
}}

/* Nhãn của 6 trường nhập */
[data-testid="stForm"] label p {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 20px !important;
    font-weight: 600 !important;
}}


/* Nội dung bên trong các ô nhập: 16px */
[data-testid="stForm"] input,
[data-testid="stForm"] input::placeholder {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 16px !important;
    font-weight: 400 !important;
}}

/* Nội dung bên trong các ô lựa chọn: 16px */
[data-testid="stForm"]
[data-baseweb="select"] [role="combobox"],
[data-testid="stForm"]
[data-baseweb="select"] [role="combobox"] * {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 16px !important;
    font-weight: 400 !important;
}}


/* Nút phân tích */
[data-testid="stFormSubmitButton"] button,
[data-testid="stFormSubmitButton"] button p {{
    font-family: Be Vietnam Pro, sans-serif !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    line-height: 1.4 !important;
}}

/* Không làm thay đổi kích thước icon */
[data-testid="stForm"] svg {{
    flex-shrink: 0;
}}



        .pd-shap-details summary {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 16px;
            list-style: none;
            cursor: pointer;
        }}
        .pd-shap-details summary::-webkit-details-marker {{ display: none; }}
        .pd-shap-details summary::marker {{ content: ""; }}
        .pd-shap-note {{ flex: 1; min-width: 0; font-size: 15px; color: {MUTED}; }}
        .pd-shap-toggle {{ flex-shrink: 0; margin-left: auto; font-size: 14px; color: #6B7280; font-weight: 400; white-space: nowrap; }}
        .pd-shap-toggle::after {{ content: " ▾"; }}
        .pd-shap-details[open] .pd-shap-toggle::after {{ content: " ▴"; }}
        .pd-shap-toggle:hover {{ text-decoration: underline; }}
        .pd-shap-details summary:focus-visible {{ outline: 2px solid #94A3B8; outline-offset: 4px; }}


        .pd-section {{font-size:24px !important;margin-top:10px !important;}}
        .pd-caption {{font-size:15px !important;}}
        .pd-step {{background:transparent !important;padding:3px 0 !important;text-transform:none !important;}}
        .pd-step .pd-step-text {{font-size:17px !important;}}
        .pd-step-num {{font-size:18px !important;background:#E3EEFF !important;}}
        .st-key-pd_form_card {{background:white;border:1px solid #E1E8F3;border-radius:16px;padding:18px 24px;}}
        .st-key-pd_form_card label p {{font-size:15px !important;}}
        .st-key-pd_form_card [data-testid="stFormSubmitButton"] button {{background:#1967D2 !important;border-radius:9px !important;min-height:48px;}}
        .st-key-pd_form_card [data-testid="stFormSubmitButton"] button p {{font-size:16px !important;}}
        .st-key-pd_form_card [data-baseweb="select"] > div, .st-key-pd_form_card [data-testid="stNumberInput"] input {{min-height:44px;}}
        .st-key-pd_form_card [data-testid="stFormSubmitButton"] button p::before {{content:"⌕";margin-right:8px;font-size:20px;}}
        .st-key-pd_form_card hr {{margin:8px 0 !important;}}
        .st-key-pd_form_card {{background:transparent !important;border:0 !important;padding:0 !important;}}
        .st-key-pd_customer, .st-key-pd_transaction {{background:#FFFFFF;border:1px solid #E1E8F3;border-radius:16px;padding:20px;min-height:350px;}}
        .st-key-pd_form_card .pd-step {{background:#E0EAFC !important;border-radius:10px;padding:14px !important;display:flex;align-items:center;gap:12px;}}
        .st-key-pd_form_card .pd-step-num {{background:#1967D2 !important;color:white !important;width:40px;height:40px;display:grid;place-items:center;flex-shrink:0;}}
        .pd-group-sub {{font-size:12px;color:#54739A;font-weight:400;margin-top:5px;}}
        .st-key-pd_form_card [data-baseweb="select"] > div, .st-key-pd_form_card [data-baseweb="input"], .st-key-pd_form_card input {{background:#F8FAFD !important;}}
        .st-key-pd_form_card [data-testid="stFormSubmitButton"] {{display:flex !important;justify-content:center !important;width:100% !important;margin-top:12px;}}
        .st-key-pd_form_card [data-testid="stFormSubmitButton"] button {{width:100% !important;min-width:0;max-width:none !important;padding:10px 24px;margin-inline:0 !important;justify-content:center !important;}}
        .pd-verdict {{display:flex;align-items:center;gap:20px;background:white;border:1px solid #E1E8F3;border-radius:16px;padding:24px;font-family:'Be Vietnam Pro',sans-serif;}}
        </style>
        """,
        unsafe_allow_html=True,
    )



def _step_title(num: str, text: str):
    st.markdown(
        f"""
        <div class="pd-step">
            <span class="pd-step-num"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{'<circle cx="12" cy="8" r="4"/><path d="M4 21v-2a8 8 0 0 1 16 0v2"/>' if num == "01" else '<rect x="2" y="5" width="20" height="14" rx="3"/><path d="M2 10h20M6 15h4"/>'}</svg></span>
            <div><span class="pd-step-text">{html.escape(text)}</span><div class="pd-group-sub">{'Đặc điểm và thời điểm giao dịch' if num == "01" else 'Đơn vị, số tiền và danh mục'}</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _section(title: str, caption: str = ""):
    st.markdown(f'<div class="pd-section">{title}</div>', unsafe_allow_html=True)
    if caption:
        st.markdown(f'<div class="pd-caption">{caption}</div>', unsafe_allow_html=True)


# =========================================================
# PAGE
# =========================================================
def _format_probability(value):
    percent = value * 100
    if 0 < percent < 0.01:
        return "nhỏ hơn 0,01%"
    if 99.99 < percent < 100:
        return "lớn hơn 99,99%"
    return f"{percent:.2f}%".replace(".", ",")


def _render_shap_chart(rows, content):
    """Biểu đồ đóng góp SHAP có trục 0 ở giữa, cùng thang đo cho mọi đặc trưng."""
    max_abs = max((abs(row[3]) for row in rows), default=0.0) or 1.0
    bars = []
    for _, name, value, score in rows:
        width = 50 * abs(score) / max_abs
        left = 50 - width if score < 0 else 50
        color = SAFE if score < 0 else FRAUD if score > 0 else MUTED
        direction = "Giảm" if score < 0 else "Tăng" if score > 0 else "Không đổi"
        score_text = f"{score:+.4f}" if score else "0.0000"
        bars.append(
            f'<div style="margin:18px 0">'
            f'<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-bottom:8px">'
            f'<span><b>{_esc(name)}</b> — {_esc(value)}</span>'
            f'<b style="color:{color}">{score_text} ({direction})</b></div>'
            f'<div role="img" aria-label="{_esc(name)}: {score_text} ({direction})" '
            f'style="position:relative;height:16px;background:#EDF1F7;border-radius:5px;overflow:hidden">'
            f'<div style="position:absolute;left:{left:.8f}%;width:{width:.8f}%;height:100%;background:{color};border-radius:4px"></div>'
            f'<div style="position:absolute;left:50%;top:0;height:100%;width:1px;background:#94A3B8"></div>'
            f'</div></div>'
        )
    chart = (
        f'<div style="font-family:Be Vietnam Pro, sans-serif;font-size:18px;line-height:1.5;color:{INK};background:white;border:1px solid {LINE};border-radius:16px;padding:24px">'
        f'<div style="display:flex;flex-wrap:wrap;gap:20px;font-weight:bold">'
        f'<span style="color:{SAFE_DEEP}">■ Giảm nghi ngờ</span>'
        f'<span style="color:{FRAUD_DEEP}">■ Tăng nghi ngờ</span></div>'
        + ''.join(bars)
        + '<details class="pd-shap-details"><summary>'
        + '<span class="pd-shap-note">Giá trị SHAP trên thang log-odds, không phải phần trăm xác suất. Độ dài thanh thể hiện độ lớn đóng góp trên cùng thang đo của giao dịch.</span>'
        + '<span class="pd-shap-toggle">Xem chi tiết</span></summary>'
        + f'<div style="margin-top:16px;border-top:1px solid {LINE};padding-top:16px;font-family:Be Vietnam Pro, sans-serif;font-size:16px;line-height:1.6;color:{INK}">{content}</div></details></div>'
    )
    st.markdown(chart, unsafe_allow_html=True)


def _render_shap(explanation, probability, threshold, label):
    _section("Giải thích kết quả dự đoán", "Các yếu tố ảnh hưởng đến quyết định của mô hình XGBoost.")
    if not isinstance(explanation, dict):
        st.info("Chưa có dữ liệu giải thích cho giao dịch này.")
        return

    def readable_value(key, value):
        value = str(value).strip("'")
        if key == "amount":
            return f"{float(value):,.2f}".translate(str.maketrans(",.", ".,"))
        if key == "step":
            return f"Step {value}"
        mapping = {"age": AGE_LABELS, "gender": GENDER_LABELS, "category": CATEGORY_LABELS}.get(key, {})
        text = mapping.get(value, value)
        return text.split("(", 1)[1].rstrip(")") if "(" in text else text

    try:
        rows = [(f["feature"], str(f["feature_label"]), readable_value(f["feature"], f["feature_value"]), float(f["shap_value"])) for f in explanation["features"]]
        if len(rows) != 6 or {r[0] for r in rows} != {"step", "amount", "age", "gender", "merchant", "category"} or not all(math.isfinite(r[3]) for r in rows):
            raise ValueError("Invalid SHAP data")
        rows.sort(key=lambda r: abs(r[3]), reverse=True)
    except (KeyError, TypeError, ValueError, OverflowError):
        st.warning("Dữ liệu giải thích không hợp lệ.")
        return

    positive = [r for r in rows if r[3] > 0]
    negative = [r for r in rows if r[3] < 0]
    neutral = [r for r in rows if r[3] == 0]
    def names(group):
        labels = [r[1].lower() for r in group]
        return " và ".join(labels) if len(labels) <= 2 else ", ".join(labels[:-1]) + " và " + labels[-1]

    def group_html(group, direction, color, heading):
        items = []
        for index, (key, name, value, score) in enumerate(group):
            rank = 1 + sum(abs(r[3]) > abs(score) for r in rows)
            tied = sum(abs(r[3]) == abs(score) for r in rows) > 1
            if rank == 1:
                detail = ("Đồng hạng ảnh hưởng lớn nhất" if tied else "Là yếu tố có mức độ ảnh hưởng lớn nhất") + f" trong sáu yếu tố, góp phần làm {direction} điểm dự đoán gian lận."
            elif rank == 2:
                detail = ("Đồng hạng ảnh hưởng thứ hai" if tied else "Có mức độ ảnh hưởng lớn thứ hai") + f", góp phần làm {direction} điểm dự đoán gian lận."
            elif len(group) > 1 and index == len(group)-1 and abs(score) < abs(group[index-1][3]):
                detail = f"Có tác động làm {direction} điểm dự đoán gian lận, với mức ảnh hưởng nhỏ nhất trong nhóm này."
            elif index > 0 and abs(score) < abs(group[index-1][3]):
                detail = f"Cũng góp phần làm {direction} điểm dự đoán gian lận, nhưng ảnh hưởng thấp hơn {group[index-1][1].lower()}."
            else:
                detail = f"Có tác động làm {direction} điểm dự đoán gian lận trong giao dịch này."
            items.append(f'<li style="margin:8px 0"><b>{_esc(name)} ({_esc(value)}):</b> {_esc(detail)}</li>')
        content = '<ul style="padding-left:24px;margin:8px 0">' + ''.join(items) + '</ul>' if items else '<p>Không có yếu tố nào thuộc nhóm này.</p>'
        return f'<div style="margin-top:18px"><b style="color:{color}">{heading}</b>{content}</div>'

    fraud = label == 1
    title = "Tại sao giao dịch này có dấu hiệu gian lận?" if fraud else "Tại sao giao dịch này được phân loại là bình thường?"
    pos_sum = math.fsum(r[3] for r in positive)
    neg_sum = -math.fsum(r[3] for r in negative)
    if pos_sum > neg_sum:
        balance = "Tổng tác động theo hướng tăng điểm dự đoán gian lận lớn hơn tổng tác động theo hướng giảm."
        if positive:
            balance += f" Trong nhóm làm tăng, {names([r for r in positive if abs(r[3]) == abs(positive[0][3])])} có ảnh hưởng mạnh nhất."
    elif neg_sum > pos_sum:
        balance = "Tổng tác động theo hướng giảm điểm dự đoán gian lận lớn hơn tổng tác động theo hướng tăng."
        if negative:
            balance += f" Trong nhóm làm giảm, {names([r for r in negative if abs(r[3]) == abs(negative[0][3])])} có ảnh hưởng mạnh nhất."
    else:
        balance = "Các đóng góp tăng và giảm điểm dự đoán cân bằng nhau."
    comparison = "đạt hoặc vượt" if probability >= threshold else "thấp hơn"
    conclusion = (balance + " Khi kết hợp các đóng góp này với điểm cơ sở của mô hình, "
        + f"xác suất mô hình dự đoán giao dịch thuộc nhóm gian lận là {_format_probability(probability)}, {comparison} ngưỡng phân loại {_format_probability(threshold)}. "
        + ("Vì vậy, hệ thống phân loại giao dịch có dấu hiệu gian lận và khuyến nghị kiểm tra thêm trước khi đưa ra quyết định xử lý." if fraud else "Vì vậy, hệ thống phân loại giao dịch là bình thường. Tuy nhiên, kết quả này không bảo đảm giao dịch hoàn toàn an toàn."))
    neutral_html = ""
    if neutral:
        neutral_names = ", ".join(f"{r[1]} ({r[2]})" for r in neutral)
        neutral_html = f'<p><b>Yếu tố không làm thay đổi điểm dự đoán:</b> {_esc(neutral_names)}.</p>'
    content = (
        f'<b>{_esc(title)}</b>'
        + group_html(positive, "tăng", FRAUD_DEEP, "1. Các yếu tố làm tăng mức độ nghi ngờ")
        + group_html(negative, "giảm", SAFE_DEEP, "2. Các yếu tố làm giảm mức độ nghi ngờ")
        + neutral_html
        + f'<div style="margin-top:18px;border-top:1px solid {LINE};padding-top:14px"><b>3. Kết luận của hệ thống</b><p style="margin:8px 0">{_esc(conclusion)}</p></div>'
    )
    _render_shap_chart(rows, content)
    st.caption("Lưu ý: Nội dung giải thích được xây dựng dựa trên TreeSHAP cho riêng giao dịch này, phản ánh mức độ đóng góp của các đặc trưng vào kết quả dự đoán của mô hình, không khẳng định nguyên nhân thực tế gây ra gian lận.")


def predict_page():

    # -------------------------------------
    # SESSION STATE
    # -------------------------------------
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None

    if "prediction_transaction" not in st.session_state:
        st.session_state.prediction_transaction = None

    if "prediction_error" not in st.session_state:
        st.session_state.prediction_error = None

    _inject_css()
        # Lấy danh sách Merchant hợp lệ từ Backend
    token = st.session_state.get("access_token")

    if not token:
        st.error("Vui lòng đăng nhập lại.")
        return

    merchant_result = get_merchants(token)

    if "error" in merchant_result:
        st.error(merchant_result["error"])
        return

    merchant_options = merchant_result.get("merchants", [])

    if not merchant_options:
        st.error("Không có danh sách Merchant hợp lệ.")
        return

    st.session_state.setdefault("predict_step", 105)
    st.session_state.setdefault("predict_amount", 200.0)

    # Mẫu cố định từ tập Test; chỉ điền form, không tự gửi dự đoán.
    samples = (
        ("Mẫu 01 – Không gian lận", 153, "2", "M", "M1823072687", 11.06, "es_transportation"),
        ("Mẫu 02 – Gian lận", 153, "4", "F", "M732195782", 4187.09, "es_travel"),
    )

    def load_sample(sample):
        _, step, age, gender, merchant, amount, category = sample
        if merchant not in merchant_options:
            st.session_state["predict_sample_error"] = "Merchant của mẫu không có trong danh sách hợp lệ."
            return
        st.session_state.update({
            "predict_step": step,
            "predict_age": age,
            "predict_gender": gender,
            "predict_merchant_select": merchant,
            "predict_amount": amount,
            "predict_category": category,
            "prediction_result": None,
            "prediction_transaction": None,
            "prediction_error": None,
            "predict_sample_error": None,
        })

    # Sidebar gửi yêu cầu chọn mẫu; xử lý trước khi tạo các widget form.
    pending_sample = st.session_state.pop("pending_test_sample", None)
    if pending_sample in (0, 1):
        load_sample(samples[pending_sample])
    if st.session_state.get("predict_sample_error"):
        st.warning(st.session_state["predict_sample_error"])

    # Tiêu đề trang đã được main.py hiển thị qua page_header(),
    # nên ở đây không lặp lại st.title nữa.

    # =========================================================
    # 1. TRANSACTION INPUT FORM
    # =========================================================
    _section(
        "Thông tin giao dịch",
        "Cung cấp đầy đủ thông tin để hệ thống thực hiện phân tích.",
    )

    with st.container(border=False, key="pd_form_card"):

        with st.form("prediction_form", clear_on_submit=False, border=False):

            left, right = st.columns(2, gap="medium")
            with left:
                with st.container(key="pd_customer"):
                    _step_title("01", "Thông tin khách hàng")
                    step = st.number_input(
                        "Thời điểm giao dịch (Step)",
                        min_value=0,
                        value=None,
                        step=1,
                        help="Thời điểm giao dịch theo dữ liệu đầu vào của hệ thống.",
                        key="predict_step",
                    )

                    age = st.selectbox(
                        "Nhóm tuổi",
                        options=list(AGE_LABELS.keys()),
                        format_func=lambda x: AGE_LABELS[x].split("(", 1)[-1].rstrip(")"),
                        help="Chọn nhóm tuổi tương ứng theo bộ dữ liệu BankSim.",
                        key="predict_age",
                    )

                    gender = st.selectbox(
                        "Giới tính",
                        options=list(GENDER_LABELS.keys()),
                        format_func=lambda x: GENDER_LABELS[x].split("(", 1)[-1].rstrip(")"),
                        help="Chọn mã giới tính theo bộ dữ liệu.",
                        key="predict_gender",
                    )

            with right:
                with st.container(key="pd_transaction"):
                    _step_title("02", "Chi tiết giao dịch")
                    merchant = st.selectbox(
                        "Mã Merchant",
                        options=merchant_options,
                        index=0,
                        help=(
                            "Chọn mã đơn vị chấp nhận giao dịch "
                            "trong bộ dữ liệu BankSim."
                        ),
                        key="predict_merchant_select",
                    )

                    amount = st.number_input(
                        "Số tiền giao dịch",
                        min_value=0.0,
                        value=None,
                        step=10.0,
                        format="%.2f",
                        help="Giá trị giao dịch cần phân tích.",
                        key="predict_amount",
                    )

                    category = st.selectbox(
                        "Danh mục giao dịch",
                        options=CATEGORIES,
                        index=12,
                        format_func=lambda x: CATEGORY_LABELS.get(x, x).split("(", 1)[-1].rstrip(")"),
                        help="Chọn danh mục tương ứng với giao dịch.",
                        key="predict_category",
                    )

            submitted = st.form_submit_button(
                "Phân tích giao dịch",
                use_container_width=True,
                type="primary",
            )

    # =========================================================
    # 2. PREDICTION PROCESSING  (giữ nguyên logic)
    # =========================================================
    if submitted:

        st.session_state.prediction_result = None
        st.session_state.prediction_transaction = None
        st.session_state.prediction_error = None

        if not merchant.strip():
            st.session_state.prediction_error = "Vui lòng nhập mã Merchant."

        elif not category.strip():
            st.session_state.prediction_error = "Vui lòng chọn danh mục giao dịch."

        elif not math.isfinite(float(amount)):
            st.session_state.prediction_error = "Số tiền giao dịch không hợp lệ."

        else:
            transaction_data = {
                "step": int(step),
                "age": age,
                "gender": gender,
                "merchant": merchant.strip(),
                "category": category.strip(),
                "amount": float(amount),
            }

            token = st.session_state.access_token

            if not token:
                st.session_state.prediction_error = (
                    "Phiên đăng nhập không hợp lệ. Vui lòng đăng nhập lại."
                )

            else:
                try:
                    with st.spinner("XGBoost đang phân tích giao dịch..."):
                        result = predict_transaction(token, transaction_data)

                    if not isinstance(result, dict):
                        st.session_state.prediction_error = (
                            "Phản hồi từ Backend không hợp lệ."
                        )

                    elif "error" in result:
                        st.session_state.prediction_error = str(result["error"])

                    else:
                        required_fields = [
                            "fraud_probability",
                            "predicted_label",
                            "threshold",
                        ]

                        if not all(field in result for field in required_fields):
                            st.session_state.prediction_error = (
                                "Backend thiếu dữ liệu kết quả dự đoán."
                            )

                        else:
                            try:
                                fraud_probability = float(result["fraud_probability"])
                                predicted_label = int(result["predicted_label"])
                                threshold = float(result["threshold"])

                                if not all([
                                    math.isfinite(fraud_probability),
                                    math.isfinite(threshold),
                                ]):
                                    raise ValueError("Giá trị xác suất không hợp lệ.")

                                if not (
                                    0 <= fraud_probability <= 1
                                    and 0 <= threshold <= 1
                                ):
                                    raise ValueError(
                                        "Xác suất hoặc threshold nằm ngoài khoảng hợp lệ."
                                    )

                                if predicted_label not in (0, 1):
                                    raise ValueError("Nhãn dự đoán không hợp lệ.")

                                st.session_state.prediction_result = {
                                    "fraud_probability": fraud_probability,
                                    "predicted_label": predicted_label,
                                    "threshold": threshold,
                                    "explanation": result.get("explanation"),
                                }
                                st.session_state.prediction_transaction = (
                                    transaction_data.copy()
                                )

                            except (ValueError, TypeError, OverflowError) as e:
                                st.session_state.prediction_error = (
                                    f"Dữ liệu dự đoán không hợp lệ: {e}"
                                )

                except Exception as e:
                    st.session_state.prediction_error = (
                        f"Không thể kết nối hoặc xử lý yêu cầu: {e}"
                    )

    # =========================================================
    # 3. ERROR
    # =========================================================
    if st.session_state.prediction_error:
        st.error(st.session_state.prediction_error, icon="⚠️")

    # =========================================================
    # 4. RESULT
    # =========================================================
    prediction = st.session_state.prediction_result
    transaction = st.session_state.prediction_transaction

    if prediction and transaction:

        probability = prediction["fraud_probability"]
        label = prediction["predicted_label"]
        threshold = prediction["threshold"]

        is_fraud = label == 1
        color = FRAUD_DEEP if is_fraud else SAFE_DEEP
        surface = "#FCE5EB" if is_fraud else "#DDF5ED"
        verdict = "Giao dịch có dấu hiệu gian lận" if is_fraud else "Giao dịch bình thường"
        _section("Kết quả phân tích")
        mark = '<path d="M12 8v5m0 3h.01"/>' if is_fraud else '<path d="m7 12 3 3 7-7"/>'
        st.markdown(f"""<div class="pd-verdict"><div style="background:{surface};color:{color};width:72px;height:72px;border-radius:50%;display:grid;place-items:center;flex-shrink:0"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 21 6v6c0 5-5 9-9 10-4-1-9-5-9-10V6z"/>{mark}</svg></div><div><div style="font-size:24px;font-weight:700;color:{color}">{verdict}</div><div style="font-size:16px;color:{MUTED};margin-top:6px">Kết quả dự đoán từ mô hình XGBoost</div></div></div>""", unsafe_allow_html=True)

        _render_shap(prediction.get("explanation"), probability, threshold, label)