import json
from pathlib import Path
import numpy as np

CLASS_NAMES = ("Thấp", "Vừa", "Cao")


def tree_to_rules(tree, feats, prune=True):
    """Rút bộ luật cứng từ cây quyết định; mặc định tỉa hai lá anh em cùng nhãn."""
    t = tree.tree_

    def walk(n, conds):
        if t.children_left[n] == -1:
            return [(conds, int(tree.classes_[np.argmax(t.value[n][0])]))]
        f, thr = feats[t.feature[n]], float(t.threshold[n])
        left_r = walk(t.children_left[n], conds + [(f, "<=", thr)])
        right_r = walk(t.children_right[n], conds + [(f, ">", thr)])
        if prune and len(left_r) == 1 and len(right_r) == 1 and left_r[0][1] == right_r[0][1]:
            return [(conds, left_r[0][1])]
        return left_r + right_r

    return walk(0, [])


def load_rules(path):
    """Đọc rules_crisp.json và chuẩn hóa điều kiện về tuple (feat, op, float(thr))."""
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    return [([(str(f), str(op), float(t)) for f, op, t in conds], int(cls)) for conds, cls in raw]


def crisp_predict(rules, X):
    """Dự đoán nhãn lớp theo bộ luật cứng."""
    out = np.zeros(len(X), dtype=int)
    for conds, cls in rules:
        ok = np.ones(len(X), dtype=bool)
        for f, op, thr in conds:
            ok &= (X[f].values <= thr) if op == "<=" else (X[f].values > thr)
        out[ok] = cls
    return out


def rule_text(conds, cls, names=CLASS_NAMES):
    """Chuyển một luật cứng sang chuỗi tiếng Việt dễ đọc."""
    return " VÀ ".join(f"{f} {op} {thr:.4f}" for f, op, thr in conds) + f"  =>  trầm cảm {names[cls]}"