

import streamlit as st
from PIL import Image, ImageDraw, ImageFilter
from io import BytesIO
import random

st.set_page_config(
    page_title="우주 천체 탐험 퀴즈",
    layout="centered"
)

st.title("🚀 신비로운 우주 천체 탐험 퀴즈")
st.caption("우주의 놀라운 비밀을 맞혀보세요!")


# =====================================
# 직접 그리는 이미지 함수
# =====================================

def make_image(kind, width=1000, height=560):
    random.seed(42)

    backgrounds = {
        "titan": ((25, 20, 20), (145, 90, 55)),
        "proxima": ((2, 5, 20), (12, 15, 45)),
        "earth": ((30, 55, 100), (240, 105, 45)),
        "mars": ((90, 75, 65), (185, 155, 130))
    }

    top, bottom = backgrounds[kind]

    img = Image.new("RGB", (width, height))
    draw = ImageDraw.Draw(img)

    # 배경 그라데이션
    for y in range(height):
        t = y / height
        color = tuple(
            int(top[i] * (1 - t) + bottom[i] * t)
            for i in range(3)
        )
        draw.line((0, y, width, y), fill=color)

    # 타이탄: 정답을 직접 알려주지 않는 풍경
    if kind == "titan":
        # 흐릿한 대기와 지평선
        haze = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        hd = ImageDraw.Draw(haze)

        for r in range(400, 50, -15):
            hd.ellipse(
                (500-r, 180-r, 500+r, 180+r),
                fill=(220, 150, 90, 5)
            )

        haze = haze.filter(ImageFilter.GaussianBlur(35))
        img = Image.alpha_composite(img.convert("RGBA"), haze)
        draw = ImageDraw.Draw(img)

        # 먼 산
        draw.polygon(
            [(0, 350), (180, 230), (330, 350),
             (520, 245), (760, 360), (1000, 250),
             (1000, 560), (0, 560)],
            fill=(75, 48, 38)
        )

        # 앞쪽 지형
        draw.polygon(
            [(0, 430), (250, 390), (500, 440),
             (760, 385), (1000, 430),
             (1000, 560), (0, 560)],
            fill=(48, 35, 30)
        )

        # 지표의 바위
        for _ in range(35):
            x = random.randint(0, width)
            y = random.randint(400, 540)
            r = random.randint(5, 20)
            draw.ellipse(
                (x-r, y-r//2, x+r, y+r//2),
                fill=(85, 60, 45)
            )

    # 프록시마 센타우리: 직접 제작한 상상도
    elif kind == "proxima":
        for _ in range(180):
            x = random.randint(0, width)
            y = random.randint(0, height)
            r = random.choice([1, 1, 2, 3])
            draw.ellipse(
                (x-r, y-r, x+r, y+r),
                fill=(220, 220, 230)
            )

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
            fill=(85, 95, 115)
        )

    # 지구 석양
    elif kind == "earth":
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
    elif kind == "mars":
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

    # 1번 - 타이탄의 비
    {
        "question": "지구가 아닌 다른 천체에도 비가 내린다. 토성의 위성 타이탄에서는 무엇이 비처럼 내릴까?",
        "image": "titan",
        "options": [
            "① 액체 메테인",
            "② 액체 질소",
            "③ 황산",
            "④ 액체 수소"
        ],
        "answer": "① 액체 메테인",
        "reason": "타이탄에서는 메테인이 증발하고 구름이 되어 비처럼 내리는 메테인 순환이 일어나.",
        "background": "✨ 우주 배경지식: 타이탄은 지구처럼 구름, 비, 강, 호수가 존재하는 독특한 천체야. 다만 지구의 물 대신 메테인과 에테인이 순환하는 환경을 가지고 있어."
    },

    # 2번 - 기존 문제 유지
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
        "background": "프록시마 센타우리는 태양보다 작고 어두운 적색왜성이야. 위 그림은 별과 행성의 모습을 이해하기 쉽게 직접 그린 상상도야."
    },

    # 3번 - 기존 문제 유지
    {
        "question": "태양 질량의 약 660억 배라는 상상을 초월하는 초거대 질량을 가졌으며, 사방으로 강력한 에너지를 토해내며 우주 최고 순위를 다투는 초대질량 블랙홀은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Ton618.png",
        "options": [
            "궁수자리 A*",
            "M87 블랙홀",
            "시그너스 X-1",
            "TON 618"
        ],
        "answer": "TON 618",
        "reason": "TON 618은 매우 거대한 질량을 가진 초대질량 블랙홀입니다.",
        "background": "✨ 우주 배경지식: TON 618은 블랙홀 주변의 가스가 강한 빛을 내뿜는 퀘이사 형태로 발견되었습니다. 중심부 블랙홀의 규모는 상상을 초월할 정도로 거대합니다."
    },

    # 4번 - 기존 문제 유지
    {
        "question": "허블과 제임스 웹 우주망원경이 포착한 가장 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 독수리 성운(M16) 내부에 위치한 이 가스 기둥은 지구로부터 약 6,500광년 떨어져 있습니다. 주로 어떤 성분으로 이루어져 있을까요?",
        "image": "https://images-assets.nasa.gov/image/PIA04200/PIA04200~orig.jpg",
        "options": [
            "고온의 플라즈마와 철 입자",
            "액체 메테인과 얼음 결정",
            "차가운 수소 가스와 우주 먼지",
            "산소 가스와 규산염 암석"
        ],
        "answer": "차가운 수소 가스와 우주 먼지",
        "reason": "창조의 기둥은 차가운 가스와 성간 먼지들이 중력으로 뭉치며 끊임없이 아기 별들이 태어나는 요람입니다.",
        "background": "✨ 우주 배경지식: 이 거대한 가스 기둥들의 길이는 수 광년에 이릅니다. 기둥 내부의 밀도가 높은 곳에서는 중력에 의해 가스가 뭉치면서 새로운 별들이 계속해서 태어나고 있습니다. 제임스 웹 망원경은 적외선 카메라를 이용해 두터운 먼지 기둥 내부의 아기 별들을 관측했습니다."
    },

    # 5번 - 지구 석양 문제, 해설에 화성 석양
    {
        "question": "지구에서 해가 질 때 하늘은 주로 어떤 색으로 물들까?",
        "image": "earth",
        "options": [
            "① 붉은색",
            "② 푸른색",
            "③ 초록색",
            "④ 보라색"
        ],
        "answer": "① 붉은색",
        "reason": "지구에서는 해가 질 때 태양빛이 대기를 길게 통과하면서 푸른빛이 많이 흩어지고, 붉은빛과 주황빛이 상대적으로 강하게 보여.",
        "background": "✨ 다른 행성의 석양은 어떨까?\n\n화성에서는 지구와 반대로 태양 주변이 푸른빛으로 보일 수 있어. 같은 태양빛도 행성의 대기와 먼지 환경에 따라 전혀 다른 석양을 만들어 낸다는 사실이 신기하지?",
        "explanation_image": "mars"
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
# 이미지 출력 함수
# =====================================

def display_quiz_image(image, caption):
    if image in ["titan", "proxima", "earth", "mars"]:
        st.image(
            make_image(image),
            caption=caption,
            use_container_width=True
        )
    else:
        try:
            st.image(
                image,
                caption=caption,
                use_container_width=True
            )
        except Exception:
            st.warning("이미지를 불러오지 못했습니다.")
            st.markdown(f"[사진 원본 보기]({image})")


# =====================================
# 퀴즈 진행
# =====================================

if idx < len(quiz_data):

    current = quiz_data[idx]

    st.divider()
    st.subheader(f"🚀 문제 {idx + 1} / {len(quiz_data)}")

    st.markdown(f"### {current['question']}")

    # 문제 사진: 정답 확인 전후 계속 표시
    display_quiz_image(
        current["image"],
        "🔭 천체 이미지"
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

        # 5번 해설에서만 화성 석양 표시
        if "explanation_image" in current:

            st.markdown("### 🔴 화성의 석양")

            st.image(
                make_image(current["explanation_image"]),
                caption="화성의 푸른 석양을 표현한 상상도",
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
