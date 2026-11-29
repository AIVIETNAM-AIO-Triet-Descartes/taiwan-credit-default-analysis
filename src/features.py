"""Biến dẫn xuất từ các cột gốc (tiêu chí D3).

Phụ trách: Thân Nguyễn Quang Triệu (milestone 1). Dùng ở: Q1, Q2, Q3, và làm đặc trưng cho Q5, Q6.
Mỗi hàm trả về Series/DataFrame mới, không sửa df đầu vào.
"""

import numpy as np
import pandas as pd

from src import config


def utilization_ratio(df, month=9, clip_negative=False):
    """Tỉ lệ sử dụng hạn mức = BILL_AMT_<month> / LIMIT_BAL (month là tháng thật, 4..9).
    Cách xử lý dư nợ âm (BILL_AMT_<month> < 0, tức khách thanh toán dư hoặc được hoàn tiền):
    - Mặc định (clip_negative=False): giữ nguyên giá trị tỉ lệ âm để phản ánh đúng trạng thái dư có.
    - Nếu clip_negative=True: cắt các giá trị âm về 0.0 (dùng khi kiểm tra độ vững D6).
    """
    if month not in range(4, 10):
        raise ValueError("month phải là tháng thực từ 4 đến 9.") 
    bill_col = f"BILL_AMT_{month}"
    limit_col = config.LIMIT_COL
    if bill_col not in df.columns or limit_col not in df.columns:
        raise ValueError(f"Cột {bill_col} hoặc {limit_col} không tồn tại trong DataFrame.")
    if (df[limit_col] <= 0).any():
        raise ValueError(f"{limit_col} phải lớn hơn 0 để tránh chia cho 0.")
    ratio = df[bill_col] / df[limit_col]
    if clip_negative:
        ratio = ratio.clip(lower=0)  # Nếu dư nợ âm, coi như tỉ lệ sử dụng = 0
    return ratio.rename(f"utilization_ratio_{month}")


def payment_ratio(df, month):
    """Tỉ lệ trả nợ tháng `month` (5..9) = PAY_AMT_<month> / BILL_AMT_<month-1>.
    Quy ước ghép tháng:
    - Số tiền thực trả trong tháng `month` (PAY_AMT_<month>) được dùng để thanh toán
      cho dư nợ sao kê của tháng liền trước đó (BILL_AMT_<month-1>).
    Cách xử lý khi dư nợ tháng trước <= 0 (BILL_AMT_<month-1> <= 0):
    - Trả về np.nan vì khách không có dư nợ dương cần thanh toán ở kỳ sao kê trước.
    """
    if month not in range(5, 10):
        raise ValueError("month phải là tháng thực từ 5 đến 9.")
    pay_col = f"PAY_AMT_{month}"
    bill_col = f"BILL_AMT_{month - 1}"
    if pay_col not in df.columns or bill_col not in df.columns:
        raise ValueError(f"Cột {pay_col} hoặc {bill_col} không tồn tại trong DataFrame.")
    ratio = df[pay_col] / df[bill_col].where(df[bill_col] > 0, np.nan)
    return ratio.rename(f"payment_ratio_{month}")

def payment_behavior_group(ratio, full_threshold, minimal_threshold):
    """Phân nhóm hành vi trả nợ từ payment_ratio: "full" / "partial" / "minimal".
    - "full":    ratio >= full_threshold (trả toàn bộ hoặc trả dư sao kê tháng trước)
    - "partial": minimal_threshold <= ratio < full_threshold (trả một phần)
    - "minimal": ratio < minimal_threshold (gần như không trả / dưới mức tối thiểu)
    - np.nan:    khi ratio là NaN (tức dư nợ sao kê tháng trước <= 0)
    Ngưỡng là tham số; người phụ trách Q2 chốt giá trị ở bước B0.
    """
    if full_threshold <= minimal_threshold:
        raise ValueError("full_threshold phải lớn hơn minimal_threshold.")
    ratio_series = pd.Series(ratio)
    result = pd.Series(np.nan, index=ratio_series.index, dtype="object", name="payment_behavior")
    result.loc[ratio_series < minimal_threshold] = "minimal"
    result.loc[(ratio_series >= minimal_threshold) & (ratio_series < full_threshold)] = "partial"
    result.loc[ratio_series >= full_threshold] = "full"
    return result


def repayment_trajectory(df, status_cols=None,delinquent_threshold=1, split_idx=3):
    """Phân loại quỹ đạo trả nợ qua 6 tháng từ các cột trạng thái PAY_*.
    Nhãn trả về: "improving" / "worsening" / "stable_good" / "stable_bad".
    Khung mặc định chia chuỗi 6 tháng (PAY_4..PAY_9) thành 2 giai đoạn (nửa đầu và nửa sau)
    và đếm số tháng trễ hạn (PAY_* >= delinquent_threshold):
    - "stable_good": không trễ hạn ở cả hai giai đoạn
    - "stable_bad":  trễ hạn ở cả hai giai đoạn với mức độ không giảm (hoặc luôn trễ)
    - "improving":   mức độ/số tháng trễ hạn ở nửa sau giảm so với nửa đầu
    - "worsening":   mức độ/số tháng trễ hạn ở nửa sau tăng so với nửa đầu
    Người phụ trách Q1 chốt định nghĩa chi tiết (và cách xử lý mã -2/-1/0) ở bước B0.
    """
    if status_cols is None:
        status_cols = config.PAY_STATUS_COLS or [f"PAY_{m}" for m in range(4, 10)]
    if not all(col in df.columns for col in status_cols):
        missing_cols = [col for col in status_cols if col not in df.columns]
        raise ValueError(f"Các cột trạng thái PAY_* sau không tồn tại trong DataFrame: {missing_cols}")
    status_data = df[status_cols]
    early_cols = status_cols[:split_idx]
    late_cols = status_cols[split_idx:]
    early_delinq = (status_data[early_cols] >= delinquent_threshold).sum(axis=1)
    late_delinq = (status_data[late_cols] >= delinquent_threshold).sum(axis=1)
    result = pd.Series("stable_bad", index=df.index, dtype="object", name="repayment_trajectory")
    result.loc[(early_delinq == 0) & (late_delinq == 0)] = "stable_good"
    result.loc[late_delinq < early_delinq] = "improving"
    result.loc[late_delinq > early_delinq] = "worsening"
    return result

