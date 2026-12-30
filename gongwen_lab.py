"""Kiểm chứng số học chính xác abstract arXiv:2612.46061.

Chỉ dùng số in trong abstract chính thức (Guangzhe Zhang, nộp
29/12/2026): 72 case hư cấu, 288 prompt, 6 thể loại; crossed audit
30 case, sở thích cố định chỉ nhìn tài liệu đạt 50% theo đối xứng,
bigram overlap 55,8% một file và 83,3% khi thêm file đối ngược khớp;
9 cấu hình giữ lại từ 8 model, mỗi cấu hình trả lời 120 prompt sửa,
1 cấu hình khác bị loại sau khi chấm; hai reviewer model cùng chấp
nhận 888/1.080; 159/270 tổ hợp cấu hình-case qua cả 4 biến thể; dẫn
đầu 119/117/111 pass; 503 cặp cùng prompt một pass một fail; overlap
một file đứng phía bản được chấp nhận 76,3%; bỏ một cấu hình mỗi lần
cho tỉ lệ 71,7-81,1%; không reviewer người. Không chạy hệ thống gốc.
"""
from fractions import Fraction
from math import comb

CASES = 72
PROMPTS = 288
GENRES = 6
CROSSED_CASES = 30
BIGRAM_ONE = Fraction(558, 1000)       # 55,8%
BIGRAM_BOTH = Fraction(833, 1000)      # 83,3%
CONFIGS = 9
MODELS = 8
EXCLUDED_CONFIGS = 1
REVISED_PROMPTS = 120
ACCEPTED = 888
SUBMISSIONS = 1080
ALL_VARIANT_PASS = 159
CONFIG_CASE = 270
VARIANTS = 4
LEADERS = (119, 117, 111)
DISCORDANT_PAIRS = 503
OVERLAP_FAVORS_ACCEPTED = Fraction(763, 1000)   # 76,3%
LOCO_LOW = Fraction(717, 1000)                  # 71,7%
LOCO_HIGH = Fraction(811, 1000)                 # 81,1%


def prompts_per_case():
    return Fraction(PROMPTS, CASES)


def crossed_share():
    return Fraction(CROSSED_CASES, CASES)


def bigram_gain():
    """Chênh điểm, tỉ lệ và phần lỗi còn lại của bigram overlap."""
    return {
        "pp": BIGRAM_BOTH - BIGRAM_ONE,
        "ratio": BIGRAM_BOTH / BIGRAM_ONE,
        "error_one": 1 - BIGRAM_ONE,
        "error_both": 1 - BIGRAM_BOTH,
        "error_reduction": (BIGRAM_BOTH - BIGRAM_ONE) / (1 - BIGRAM_ONE),
    }


def smallest_common_denominator(limit=2000):
    """n nhỏ nhất mà cả 55,8% và 83,3% đều là k/n làm tròn 1 chữ số.

    Chỉ là kiểm tra tương thích: abstract không in mẫu số. n=120
    (67/120 và 100/120) cũng bằng 30 case x 4 biến thể, nhưng đó là
    suy đoán khớp số, không phải điều abstract khẳng định.
    """
    for n in range(1, limit + 1):
        ks = [k for k in range(n + 1) if round(100 * k / n, 1) == 55.8]
        js = [j for j in range(n + 1) if round(100 * j / n, 1) == 83.3]
        if ks and js:
            return n, ks[0], js[0]
    return None


def acceptance_rate():
    return Fraction(ACCEPTED, SUBMISSIONS)


def all_variant_bounds():
    """Cận của số tổ hợp qua cả 4 biến thể given tổng số fail.

    192 fail rải 1/tổ hợp thì chỉ 78 tổ hợp sạch; dồn 4/tổ hợp thì
    222 tổ hợp sạch. Quan sát 159 nằm giữa. Nếu 4 biến thể độc lập
    với p = tỉ lệ chấp nhận từng bài, kỳ vọng p^4 thấp hơn quan sát.
    """
    failures = SUBMISSIONS - ACCEPTED
    failed_combos = CONFIG_CASE - ALL_VARIANT_PASS
    return {
        "failures": failures,
        "failed_combos": failed_combos,
        "failures_per_failed_combo": Fraction(failures, failed_combos),
        "min_all_pass": CONFIG_CASE - failures,
        "max_all_pass": CONFIG_CASE - failures // VARIANTS,
        "observed_rate": Fraction(ALL_VARIANT_PASS, CONFIG_CASE),
        "independent_rate": acceptance_rate() ** VARIANTS,
    }


def leader_stats():
    """Dẫn đầu so với trung bình và phần còn lại (giả định mẫu số 120)."""
    rest = ACCEPTED - sum(LEADERS)
    return {
        "rates": tuple(Fraction(x, REVISED_PROMPTS) for x in LEADERS),
        "gaps": (LEADERS[0] - LEADERS[1], LEADERS[1] - LEADERS[2]),
        "mean_per_config": Fraction(ACCEPTED, CONFIGS),
        "rest_total": rest,
        "rest_mean": Fraction(rest, CONFIGS - len(LEADERS)),
    }


def discordance():
    """503 cặp bất đồng trên tổng số cặp cùng prompt có thể có."""
    total_pairs = REVISED_PROMPTS * comb(CONFIGS, 2)
    p = acceptance_rate()
    return {
        "total_pairs": total_pairs,
        "rate": Fraction(DISCORDANT_PAIRS, total_pairs),
        "independent_rate": 2 * p * (1 - p),
        "independent_expected": total_pairs * 2 * p * (1 - p),
    }


def excluded_config_range():
    """Nếu cấu hình bị loại sau chấm được tính: tỉ lệ chấp nhận có thể.

    Cấu hình thứ 10 trả lời 120 prompt, số pass không in nên tổng
    chấp nhận nằm trong [888, 1008] trên 1.200.
    """
    total = SUBMISSIONS + REVISED_PROMPTS
    return (Fraction(ACCEPTED, total),
            Fraction(ACCEPTED + REVISED_PROMPTS, total))


def loco_width():
    return LOCO_HIGH - LOCO_LOW
