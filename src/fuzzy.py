import numpy as np

BIG = 1e9


def trimf(x, params):
    """Hàm thuộc tam giác với bộ tham số (a, b, c), thỏa mãn a <= b <= c."""
    a, b, c = params
    if not (a <= b <= c):
        raise ValueError(f"Tham số trimf không hợp lệ: {(a, b, c)}")

    x_arr = np.asarray(x, dtype=float)
    left = (x_arr - a) / (b - a) if b > a else np.where(x_arr >= b, 1.0, 0.0)
    right = (c - x_arr) / (c - b) if c > b else np.where(x_arr <= b, 1.0, 0.0)
    mu = np.maximum(0.0, np.minimum(left, right))
    return float(mu) if np.ndim(x) == 0 else mu


def trapmf(x, params):
    """Hàm thuộc hình thang với bộ tham số (a, b, c, d), thỏa mãn a <= b <= c <= d."""
    a, b, c, d = params
    if not (a <= b <= c <= d):
        raise ValueError(f"Tham số trapmf không hợp lệ: {(a, b, c, d)}")

    x_arr = np.asarray(x, dtype=float)
    left = (x_arr - a) / (b - a) if b > a else np.where(x_arr >= b, 1.0, 0.0)
    right = (d - x_arr) / (d - c) if d > c else np.where(x_arr <= c, 1.0, 0.0)
    mu = np.maximum(0.0, np.minimum(np.minimum(left, 1.0), right))
    return float(mu) if np.ndim(x) == 0 else mu


def three_sets(x, p10, p50, p90):
    """Ba tập Thấp / Vừa / Cao theo mốc (p10, p50, p90); vai trái/phải kéo ra vô hạn."""
    if not (p10 < p50 < p90):
        raise ValueError(f"Cần thỏa mãn p10 < p50 < p90, nhận được: {(p10, p50, p90)}")
    return {
        "Thấp": trapmf(x, (-BIG, -BIG, p10, p50)),
        "Vừa":  trimf(x, (p10, p50, p90)),
        "Cao":  trapmf(x, (p50, p90, BIG, BIG)),
    }


def ramp(x, op, thr, w):
    """Độ thuộc của (x > thr) hoặc (x <= thr) với đường dốc rộng w, bằng 0.5 tại x = thr."""
    if op not in (">", "<="):
        raise ValueError(f"op không hợp lệ: {op}")
    x_arr = np.asarray(x, dtype=float)
    mu_gt = (x_arr > thr).astype(float) if w <= 1e-12 else np.clip(0.5 + (x_arr - thr) / w, 0.0, 1.0)
    return mu_gt if op == ">" else (1.0 - mu_gt)


Y_GRID = np.linspace(-1.0, 3.0, 401)
MF_OUT = np.vstack([
    trimf(Y_GRID, (-1.0, 0.0, 1.0)),
    trimf(Y_GRID, (0.0, 1.0, 2.0)),
    trimf(Y_GRID, (1.0, 2.0, 3.0)),
])


def defuzz_centroid(class_scores):
    """Giải mờ trọng tâm Mamdani trên [-1, 3]; trả về (y_star, nhãn lớp)."""
    clipped = np.minimum(class_scores[:, :, None], MF_OUT[None, :, :])
    agg = np.max(clipped, axis=1)
    denom = np.sum(agg, axis=1)
    y_star = np.sum(agg * Y_GRID[None, :], axis=1) / np.where(denom == 0, 1.0, denom)
    return y_star, np.digitize(y_star, bins=[0.5, 1.5])


def fuzzy_predict(rules, X, stds, k, method="centroid", return_rule_acts=False):
    """Suy diễn mờ Mamdani cho toàn bộ bảng X theo độ rộng w_f = k * stds[f]."""
    n = len(X)
    class_scores = np.zeros((n, 3), dtype=float)
    rule_acts = np.zeros((n, len(rules)), dtype=float)
    for r_idx, (conds, cls) in enumerate(rules):
        act = np.ones(n, dtype=float)
        for f, op, thr in conds:
            act = np.minimum(act, ramp(X[f].values, op, thr, k * stds[f]))
        rule_acts[:, r_idx] = act
        class_scores[:, cls] = np.maximum(class_scores[:, cls], act)
    if method == "centroid":
        _, preds = defuzz_centroid(class_scores)
    elif method == "argmax":
        preds = np.argmax(class_scores, axis=1)
    else:
        raise ValueError("method phải là 'centroid' hoặc 'argmax'")
    return (preds, rule_acts) if return_rule_acts else preds