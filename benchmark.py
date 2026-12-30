"""In 6 bảng kiểm chứng từ abstract arXiv:2612.46061."""
from gongwen_lab import (
    ACCEPTED, CASES, CONFIGS, CROSSED_CASES, DISCORDANT_PAIRS, GENRES,
    LEADERS, MODELS, PROMPTS, SUBMISSIONS, acceptance_rate,
    all_variant_bounds, bigram_gain, crossed_share, discordance,
    excluded_config_range, leader_stats, loco_width, prompts_per_case,
    smallest_common_denominator,
)


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("Bảng 1 — Census abstract")
print(f"  {CASES} case hư cấu, {PROMPTS} prompt ({prompts_per_case()} prompt/case), "
      f"{GENRES} thể loại; crossed audit {CROSSED_CASES} case = {pct(crossed_share())}")
print(f"  {CONFIGS} cấu hình giữ lại từ {MODELS} model, 1 cấu hình loại sau chấm; "
      f"reviewer: 2 model, 0 người")

print("Bảng 2 — Bigram overlap một file vs thêm file đối ngược")
g = bigram_gain()
print(f"  55,8% -> 83,3%: +{float(g['pp']) * 100:.1f} điểm, tỉ lệ {float(g['ratio']):.4f}x")
print(f"  lỗi {pct(g['error_one'])} -> {pct(g['error_both'])}, "
      f"giảm lỗi tương đối {pct(g['error_reduction'])}")
n, k, j = smallest_common_denominator()
print(f"  mẫu số chung nhỏ nhất tương thích làm tròn: n={n} ({k}/{n}, {j}/{n}); "
      "abstract không in mẫu số nên đây chỉ là khớp số")

print("Bảng 3 — Chấp nhận từng bài vs qua cả 4 biến thể")
b = all_variant_bounds()
print(f"  chấp nhận {ACCEPTED}/{SUBMISSIONS} = {pct(acceptance_rate())}; "
      f"qua cả 4 biến thể 159/270 = {pct(b['observed_rate'])}")
print(f"  {b['failures']} fail trên {b['failed_combos']} tổ hợp hỏng "
      f"({float(b['failures_per_failed_combo']):.2f} fail/tổ hợp); "
      f"cận tổ hợp sạch [{b['min_all_pass']}, {b['max_all_pass']}]")
print(f"  nếu 4 biến thể độc lập p^4 = {pct(b['independent_rate'])}, "
      "thấp hơn quan sát: fail dồn theo tổ hợp/case, không rải đều")

print("Bảng 4 — Dẫn đầu và phần còn lại")
s = leader_stats()
print(f"  dẫn đầu {LEADERS} trên 120: " +
      ", ".join(pct(r) for r in s["rates"]) +
      f"; chênh {s['gaps'][0]} rồi {s['gaps'][1]} bài")
print(f"  trung bình {float(s['mean_per_config']):.2f}/cấu hình; "
      f"6 cấu hình còn lại tổng {s['rest_total']}, "
      f"trung bình {float(s['rest_mean']):.2f} — khoảng cách dẫn đầu-phần còn lại "
      "lớn hơn khoảng cách giữa ba dẫn đầu")

print("Bảng 5 — Cặp bất đồng cùng prompt")
d = discordance()
print(f"  {DISCORDANT_PAIRS} cặp một pass một fail trên {d['total_pairs']} cặp "
      f"= {pct(d['rate'])}")
print(f"  độc lập với p={pct(acceptance_rate())} kỳ vọng {pct(d['independent_rate'])} "
      f"({float(d['independent_expected']):.0f} cặp): prompt khó/dễ khác nhau "
      "hoặc cấu hình tương quan, abstract không tách hai nguyên nhân")

print("Bảng 6 — Loại sau chấm và bỏ-một-cấu-hình")
lo, hi = excluded_config_range()
print(f"  tính cả cấu hình bị loại: tỉ lệ chấp nhận có thể {pct(lo)}-{pct(hi)} "
      "tùy số pass không in của nó; loại sau khi chấm nên hướng lệch không đọc được")
print(f"  bỏ một cấu hình: tỉ lệ 71,7-81,1%, dải rộng {float(loco_width()) * 100:.1f} điểm; "
      "mẫu số và tỉ lệ gốc của chỉ số này không in, "
      "và 76,3% overlap cũng không mẫu số (384/503 chỉ là một khớp số)")
