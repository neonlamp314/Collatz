import colorsys

def rainbow_color(x: float, speed: float = 0.001):
    """
    x: 커지는 숫자 (0, 1, 2, 3, ...)
    speed: 색이 얼마나 빨리 변할지 조절 (기본 0.1)
    
    return: (r, g, b) 0~255 정수 튜플
    """
    # hue는 0~1 사이에서만 의미가 있으니, 1로 나눈 나머지를 사용
    h = (x * speed) % 1.0   # 연속적인 무지개 효과
    s = 1.0                 # 채도 최대
    v = 1.0                 # 명도 최대

    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    # 0~1 범위를 0~255 정수로 변환
    return int(r * 255), int(g * 255), int(b * 255)

# 예시: 0부터 20까지 숫자에 대한 색 출력
if __name__ == "__main__":
    for i in range(21):
        print(i, rainbow_color(i))
