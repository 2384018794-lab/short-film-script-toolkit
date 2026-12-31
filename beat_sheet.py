#!/usr/bin/env python3
import sys
BEATS = [
    (0.00, 0.05, "困局特写 Dilemma close-up"),
    (0.05, 0.15, "任务/规则确立 Task or rule established"),
    (0.15, 0.65, "同一动作三次变义 Same action, three meanings"),
    (0.65, 0.80, "最低点静默气口 Lowest point, silent breathing space"),
    (0.80, 0.92, "反转/意义重构 Reversal or meaning reconstruction"),
    (0.92, 1.00, "回扣首镜余韵 Echo of the opening shot"),
]
def fmt(s):
    return f"{int(s)//60}:{int(s)%60:02d}"
def main():
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 240
    print(f"Beat sheet for {fmt(total)} ({total}s)")
    for start, end, name in BEATS:
        print(f"{fmt(total*start)}-{fmt(total*end)}  {name}")
if __name__ == "__main__":
    main()
