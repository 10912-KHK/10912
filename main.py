
import streamlit as st
from PIL import Image, ImageDraw, ImageFilter
from io import BytesIO
import random
import math

# =====================================
# 페이지 설정
# =====================================

st.set_page_config(
    page_title="우주 천체 탐험 퀴즈",
    layout="centered"
)

st.title("🚀 신비로운 우주 천체 탐험 퀴즈")
st.caption("우주의 놀라운 비밀을 맞혀보세요!")


# =====================================
# 직접 그리는 우주 이미지 함수
# =====================================

def make_image(kind, width=1000, height=560):
    random.seed(42)

    backgrounds = {
        "red_star": ((5, 5, 20), (55, 5, 12)),
        "proxima": ((2, 5, 20), (12, 15, 45)),
        "blackhole": ((2, 2, 15), (30, 5, 35)),
        "venus": ((2, 5, 20), (15, 20, 45)),
        "earth_sunset": ((30, 55, 100), (240, 105, 45)),
        "mars_sunset": ((90, 75, 65), (185, 155, 130))
    }

    top, bottom = backgrounds[kind]

    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    for y in range(height):
        t = y / height
        color = tuple(
            int(top[i] * (1 - t) + bottom[i] * t)
            for i in range(3)
        )
        draw.line((0, y, width, y), fill=color)

    # 별
    if kind in ["red_star", "proxima", "blackhole", "venus"]:
        for _ in range(180):
            x = random.randint(0, width)
            y = random.randint(0, height)
            r = random.choice([1, 1, 2, 3])
            brightness = random.randint(130, 255)
            draw.ellipse(
                (x-r, y-r, x+r, y+r),
                fill=(brightness, brightness, brightness)
            )

    # 1번: 붉은 초거성 이미지 (교체)
    if kind == "red_star":
        cx, cy = 500, 280

        # 별 주변의 넓은 붉은 가스층
        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)

        for r in range(290, 80, -5):
            alpha = max(3, int(65 * (1 - r / 330)))
            gd.ellipse(
                (cx-r, cy-r, cx+r, cy+r),
                fill=(255, 45, 15, alpha)
            )

        glow = glow.filter(ImageFilter.GaussianBlur(45))
        img = Image.alpha_composite(img.convert("RGBA"), glow)
        draw = ImageDraw.Draw(img)

        # 불규칙한 별 표면
        draw.ellipse(
            (cx-190, cy-170, cx+190, cy+170),
            fill=(135, 25, 12)
        )

        draw.ellipse(
            (cx-175, cy-160, cx+175, cy+160),
            fill=(205, 48, 15)
        )

        # 표면의 밝고 어두운 영역
        for _ in range(180):
            x = random.randint(cx-165, cx+165)
            y = random.randint(cy-150, cy+150)

            if ((x-cx)/175)**2 + ((y-cy)/160)**2 <= 1:
                r = random.randint(5, 25)
                shade = random.choice([
                    (255, 100, 35, 150),
                    (255, 145, 55, 130),
                    (120, 20, 10, 100),
                    (245, 70, 20, 120)
                ])

                draw.ellipse(
                    (x-r, y-r, x+r, y+r),
                    fill=shade
                )

        # 별 표면의 빛나는 가장자리
        draw.arc(
            (cx-190, cy-170, cx+190, cy+170),
            start=200,
            end=340,
            fill=(255, 120, 55),
            width=5
        )

        # 주변으로 퍼지는 가스 구조
        for _ in range(35):
            x = random.randint(cx-280, cx+280)
            y = random.randint(cy-220, cy+220)
            r = random.randint(8, 30)

            draw.ellipse(
                (x-r, y-r//2, x+r, y+r//2),
                fill=(150, 35, 25, 65)
            )

        img = img.filter(ImageFilter.GaussianBlur(1))

    # 프록시마 센타우리
    elif kind == "proxima":
        cx, cy = 300, 260

        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)

        for r in range(180, 30, -8):
            gd.ellipse(
                (cx-r, cy-r, cx+r, cy+r),
                fill=(255, 55, 20, 12)
            )

        glow = glow.filter(ImageFilter.GaussianBlur(35))
        img = Image.alpha_composite(img.convert("RGBA"), glow)
        draw = ImageDraw.Draw(img)

        draw.ellipse(
            (cx-75, cy-75, cx+75, cy+75),
            fill=(210, 55, 30)
        )
        draw.ellipse(
            (cx-60, cy-60, cx+60, cy+60),
            fill=(255, 110, 65)
        )

        draw.arc(
            (180, 100, 850, 470),
            start=0,
            end=360,
            fill=(100, 130, 190),
            width=2
        )

        draw.ellipse(
            (730, 330, 870, 470),
            fill=(65, 75, 100)
        )
        draw.ellipse(
            (750, 340, 870, 460),
            fill=(100, 110, 130)
        )

    # 블랙홀
    elif kind == "blackhole":
        cx, cy = 500, 280

        draw.ellipse(
            (170, 185, 830, 375),
            fill=(150, 65, 20)
        )
        draw.ellipse(
            (200, 205, 800, 355),
            fill=(255, 155, 45)
        )
        draw.ellipse(
            (270, 225, 730, 335),
            fill=(255, 205, 100)
        )
        draw.ellipse(
            (350, 190, 650, 370),
            fill=(5, 5, 15)
        )
        draw.ellipse(
            (380, 205, 620, 355),
            fill=(0, 0, 0)
        )

    # 금성
    elif kind == "venus":
        draw.ellipse(
            (390, 150, 610, 370),
            fill=(125, 110, 95)
        )
        draw.ellipse(
            (410, 160, 590, 350),
            fill=(170, 145, 115)
        )

    # 지구 석양
    elif kind == "earth_sunset":
        draw.ellipse(
            (430, 250, 570, 390),
            fill=(255, 235, 170)
        )

        draw.rectangle(
            (0, 390, width, height),
            fill=(15, 35, 65)
        )

        for i in range(15):
            y = 395 + i * 9
            draw.line(
                (420-i*8, y, 580+i*8, y),
                fill=(255, max(80, 190-i*7), 80),
                width=3
            )

        for _ in range(35):
            x = random.randint(0, width)
            y = random.randint(300, 430)
            draw.ellipse(
                (x, y, x+random.randint(40, 130), y+15),
                fill=(95, 75, 80)
            )

    # 화성 석양
    elif kind == "mars_sunset":
        draw.polygon(
            [
                (0, 390), (180, 350), (340, 385),
                (520, 345), (720, 390), (1000, 350),
                (1000, 560), (0, 560)
            ],
            fill=(85, 55, 42)
        )

        glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)

        for r in range(180, 20, -8):
            gd.ellipse(
                (500-r, 280-r, 500+r, 280+r),
                fill=(80, 145, 255, 10)
            )

        glow = glow.filter(ImageFilter.GaussianBlur(30))
        img = Image.alpha_composite(img.convert("RGBA"), glow)
        draw = ImageDraw.Draw(img)

        draw.ellipse(
            (485, 265, 515, 295),
            fill=(220, 225, 255)
        )

    output = BytesIO()
    img.convert("RGB").save(output, format="PNG")
    output.seek(0)

    return output


# =====================================
# 퀴즈 데이터
# =====================================

quiz_data = [

    {
        "question": "방패자리 방향에 있는 거대한 붉은 초거성입니다. 태양계 중심에 놓는다면 표면이 토성 궤도 부근까지 뻗을 수 있을 정도로 거대한 이 별은 무엇일까요?",
        "image": "red_star",
        "options": [
            "베텔게우스",
            "안타레스",
            "스테파니손 2-18",
            "VY 캔니스 마요리스"
        ],
        "answer": "스테파니손 2-18",
        "reason": "스테파니손 2-18은 관측된 별 중 가장 거대한 별 후보로 꼽히는 붉은 초거성입니다. 다만 크기 추정에는 불확실성이 있습니다.",
        "background": "✨ 우주 배경지식: 이 별은 너무 멀리 떨어져 있어 표면을 직접 촬영할 수 없습니다. 크기는 관측 자료를 바탕으로 추정합니다."
    },

    {
        "question": "태양을 제외하고 지구에서 가장 가까운 별은 무엇일까?",
        "image": "proxima",
        "options": [
            "① 시리우스",
            "② 프록시마 센타우리",
            "③ 알파 센타우리 A",
            "④ 베텔게우스"
        ],
        "answer": "② 프록시마 센타우리",
        "reason": "프록시마 센타우리는 지구에서 약 4.24광년 떨어져 있어. 빛의 속도로 이동해도 4년이 넘게 걸리는 거리야.",
        "background": "✨ 우주 배경지식: 프록시마 센타우리는 태양보다 작고 어두운 적색왜성이야. 위 그림은 별과 행성의 모습을 이해하기 쉽게 직접 그린 상상도야."
    },

    {
        "question": "태양 질량의 수백억 배에 달하는 것으로 추정되는 엄청난 질량을 가진 초대질량 블랙홀은 무엇일까요?",
        "image": "blackhole",
        "options": [
            "궁수자리 A*",
            "M87 블랙홀",
            "시그너스 X-1",
            "TON 618"
        ],
        "answer": "TON 618",
        "reason": "TON 618은 매우 거대한 질량을 가진 초대질량 블랙홀입니다.",
        "background": "✨ 우주 배경지식: TON 618은 블랙홀 주변의 가스가 강한 빛을 내뿜는 퀘이사 형태로 발견되었습니다. 블랙홀 자체는 빛을 내지 않지만 주변 물질은 매우 밝게 빛날 수 있습니다."
    },

    {
        "question": "태양계에서 자전 한 번에 걸리는 시간이 공전 한 번보다 더 긴 행성은 무엇일까?",
        "image": "venus",
        "options": [
            "① 수성",
            "② 금성",
            "③ 지구",
            "④ 화성"
        ],
        "answer": "② 금성",
        "reason": "금성은 한 번 자전하는 데 약 243일이 걸리지만, 태양을 한 바퀴 도는 데는 약 225일이 걸려.",
        "background": "✨ 우주 배경지식: 금성에서는 하루가 1년보다 길어. 우리가 지구에서 경험하는 하루와 1년의 관계가 다른 행성에서는 완전히 달라질 수 있어."
    },

    {
        "question": "지구에서 해가 질 때 하늘은 주로 어떤 색으로 물들까?",
        "image": "earth_sunset",
        "options": [
            "① 붉은색",
            "② 푸른색",
            "③ 초록색",
            "④ 보라색"
        ],
        "answer": "① 붉은색",
        "reason": "지구에서는 해가 질 때 태양빛이 대기를 길게 통과하면서 푸른빛이 많이 흩어지고, 붉은빛과 주황빛이 상대적으로 강하게 보이게 돼.",
        "background": "✨ 다른 행성의 석양은 어떨까?\n\n화성에서는 지구와 반대로 태양 주변이 푸른빛으로 보일 수 있어!\n\n같은 태양빛도 행성의 대기와 먼지 환경에 따라 전혀 다른 석양을 만들어 낸다는 사실이 정말 신기하지?",
        "explanation_image": "mars_sunset"
    }
]


# =====================================
# 세션 상태 초기화
# =====================================

if "game_state" not in st.session_state:
    st.session_state.game_state = {
        "current_idx": 0,
        "score": 0,
        "submitted": False,
        "scored_questions": set()
    }

state = st.session_state.game_state
idx = state["current_idx"]


# =====================================
# 퀴즈 진행
# =====================================

if idx < len(quiz_data):

    current = quiz_data[idx]

    st.divider()
    st.subheader(f"🚀 문제 {idx + 1} / {len(quiz_data)}")

    st.markdown(f"### {current['question']}")

    # 문제 사진은 정답 확인 전후 모두 표시
    st.image(
        make_image(current["image"]),
        caption="🔭 우주 이미지",
        use_container_width=True
    )

    st.divider()

    choice = st.radio(
        "정답을 선택하세요:",
        current["options"],
        key=f"radio_{idx}",
        disabled=state["submitted"]
    )

    if not state["submitted"]:

        if st.button(
            "정답 확인하기",
            key=f"submit_{idx}",
            use_container_width=True
        ):

            state["submitted"] = True

            if choice == current["answer"]:
                if idx not in state["scored_questions"]:
                    state["score"] += 1
                    state["scored_questions"].add(idx)

            st.rerun()

    if state["submitted"]:

        st.divider()

        if choice == current["answer"]:
            st.success("⭕ 정답입니다!")
        else:
            st.error(
                f"❌ 오답입니다! 정답은 **{current['answer']}**입니다."
            )

        st.markdown("### 📖 정답 해설")
        st.write(current["reason"])

        st.info(current["background"])

        # 5번은 해설에서 화성 석양 이미지 표시
        if "explanation_image" in current:

            st.markdown("### 🔴 화성에서 본 석양")

            st.image(
                make_image(current["explanation_image"]),
                caption="화성에서 관측할 수 있는 푸른 석양의 상상도",
                use_container_width=True
            )

        st.divider()

        if st.button(
            "다음 문제로 이동 ➡️",
            key=f"next_{idx}",
            use_container_width=True
        ):

            state["current_idx"] += 1
            state["submitted"] = False

            st.rerun()


# =====================================
# 모든 문제 완료
# =====================================

else:

    st.balloons()

    st.title("🌌 우주 탐험 완료!")
    st.success("모든 문제를 해결하셨습니다!")

    st.metric(
        label="최종 획득 점수",
        value=f"{state['score']} / {len(quiz_data)}"
    )

    if st.button(
        "다시 도전하기 🔄",
        use_container_width=True
    ):

        st.session_state.game_state = {
            "current_idx": 0,
            "score": 0,
            "submitted": False,
            "scored_questions": set()
        }

        st.rerun()
