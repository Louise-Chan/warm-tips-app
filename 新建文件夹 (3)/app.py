from flask import Flask, render_template, jsonify
import random
import time
import threading

app = Flask(__name__)

# 温馨提示列表
tips = [
    '多喝水哦～', '保持微笑呀', '每天都要元气满满',
    '记得吃水果', '保持好心情', '好好爱自己', '我想你了',
    '梦想成真', '期待下一次见面', '金榜题名', '顺顺利利', '早点休息',
    '愿所有烦恼都消失', '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
]

# 背景颜色列表
bg_colors = [
    'lightpink', 'skyblue', 'lightgreen', 'lavender',
    'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
    'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tip')
def get_tip():
    tip = random.choice(tips)
    bg_color = random.choice(bg_colors)
    return jsonify({
        'tip': tip,
        'bg_color': bg_color
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
