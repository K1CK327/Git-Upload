name = input("请输入你的名字：")
score_text = input("请输入你的分数：")

if not score_text.isdigit():
    print("分数请输入整数！")
else:
    score = int(score_text)

    if score < 0 or score > 100:
        print("分数必须在 0 到 100 之间！")
    else:
        if score == 100:
            level = "满分"
            message = "太棒了！"
        elif score >= 90 and score <= 99:
            level = "优秀"
            message = "继续保持！"
        elif score >= 80 and score <= 89:
            level = "良好"
            message = "很不错！"
        elif score >= 60 and score <= 79:
            level = "及格"
            message = "继续加油！"
        else:
            level = "不及格"
            message = "别灰心，继续练习。"

        print(f"{name}，你的分数是 {score}，等级是：{level}。{message}")
