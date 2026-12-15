


import streamlit as st
from pathlib import Path
import requests
from PIL import Image
from io import BytesIO

# 페이지 설정
st.set_page_config(page_title="우주 천체 탐험 퀴즈", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
ASSET_DIR = BASE_DIR / "assets"

# 디자인
st.markdown("""
<style>
.stApp {
    background:
      radial-gradient(circle at 15% 15%, rgba(73,45,135,.45), transparent 28%),
      radial-gradient(circle at 85% 20%, rgba(20,83,150,.35), transparent 30%),
      linear-gradient(145deg, #05091c 0%, #101238 52%, #070b20 100%);
}
.block-container { max-width: 1500px; padding-top: 1.2rem; padding-bottom: 2rem; }
h1 { text-align:center; color:#f5f4ff !important; font-weight:900 !important; }
.subtitle { text-align:center; color:#d9e5ff; font-size:1.08rem; margin-top:-8px; margin-bottom:22px; }

/* 문제 카드 배경과 글자색 */
[class*="st-key-question-card-"] {
    background: #fbfaff !important;
    border: 2px solid #6654db !important;
    border-radius: 18px !important;
    padding: 14px 14px 12px 14px !important;
    box-shadow: 0 5px 18px rgba(0,0,0,.35);
}
[class*="st-key-question-card-"] p,
[class*="st-key-question-card-"] label,
[class*="st-key-question-card-"] [data-testid="stMarkdownContainer"],
[class*="st-key-question-card-"] [data-testid="stMarkdownContainer"] p,
[class*="st-key-question-card-"] [data-testid="stMarkdownContainer"] strong,
[class*="st-key-question-card-"] [data-testid="stRadio"] label,
[class*="st-key-question-card-"] [data-testid="stCaptionContainer"] {
    color: #17172b !important;
}
.question-tag {
    display:inline-block; background:linear-gradient(90deg,#5127a8,#5144d8);
    color:#ffffff !important; border-radius:20px; padding:5px 13px; font-weight:800;
    margin-bottom:8px; font-size:.95rem;
}
.question-text {
    color:#17172b !important;
    font-size:1.02rem;
    font-weight:750;
    line-height:1.48;
    min-height:74px;
}
[class*="st-key-question-card-"] .stButton > button {
    background:linear-gradient(90deg,#1678e8,#2675d9) !important;
    color:#ffffff !important;
    border:0 !important;
    border-radius:24px !important;
    font-weight:800 !important;
    min-height:42px;
    width:100%;
}
[class*="st-key-question-card-"] .stButton > button:hover {
    background:linear-gradient(90deg,#398ff4,#4b8df0) !important;
    color:#ffffff !important;
}
.finish-card {
    min-height:450px;
    border:2px solid #7757e9;
    border-radius:18px;
    padding:28px 16px;
    text-align:center;
    color:white;
    background:radial-gradient(circle at 50% 30%, #292c69, #090f2d 72%);
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
}
.finish-card h2 { color:#ffe27a; font-size:1.8rem; }
.finish-card p { color:#fff; font-weight:700; }
.score { font-size:2.6rem; color:#ffdc62; font-weight:900; }
@media (max-width: 800px) {
  .block-container { padding-left:.6rem; padding-right:.6rem; }
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 🚀 신비로운 우주 천체 탐험 퀴즈")
st.markdown(
    '<div class="subtitle">우주의 놀라운 비밀을 맞혀보세요!</div>',
    unsafe_allow_html=True
)


# 이미지 파일 확인
def show_local_image(filename, caption=None):
    image_path = ASSET_DIR / filename

    if not image_path.is_file():
        st.error(f"이미지 파일을 찾을 수 없습니다: assets/{filename}")
        st.caption("app.py와 assets 폴더가 같은 위치에 있는지 확인해 주세요.")
        return

    try:
        st.image(
            str(image_path),
            caption=caption,
            use_container_width=True
        )
    except Exception:
        st.error(f"이미지를 표시하지 못했습니다: {filename}")


# 화성 이미지 출력
def show_mars_image(url):
    try:
        response = requests.get(
            url,
            timeout=20,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        image = Image.open(
            BytesIO(response.content)
        ).convert("RGB")

        st.image(
            image,
            caption="화성의 푸른 석양",
            use_container_width=True
        )

    except Exception:
        st.warning(
            "화성 사진을 불러오지 못했습니다. "
            "아래 NASA 원본 페이지에서 확인할 수 있어요."
        )
        st.markdown(
            "[NASA 화성 석양 사진 보기]"
            "(https://science.nasa.gov/resource/sunset-at-mars-gale-crater-curiosity/)"
        )


# 퀴즈 데이터
questions = [

    # 1번
    {
        "q": "방패자리 방향에 있는 거대한 붉은 초거성입니다. 태양계 중심에 놓는다면 표면이 토성 궤도 부근까지 뻗을 수 있을 정도로 거대한 이 별은 무엇일까요?",
        "image": "question1.webp",
        "options": [
            "베텔게우스",
            "안타레스",
            "스테파니손 2-18",
            "VY 캔니스 마요리스"
        ],
        "answer": "스테파니손 2-18",
        "reason": "스테파니손 2-18은 관측된 별 중 가장 거대한 별 후보로 꼽히는 붉은 초거성입니다. 다만 크기 추정에는 불확실성이 있습니다.",
        "background": "✨ 우주 배경지식: 이 별은 너무 멀리 떨어져 있어 표면을 직접 촬영할 수 없습니다. 사진은 적외선 관측으로 포착한 주변 모습."
    },

    # 2번
    {
        "q": "태양을 제외하고 지구에서 가장 가까운 별은 무엇일까?",
        "image": "question2.webp",
        "options": [
            "① 시리우스",
            "② 프록시마 센타우리",
            "③ 알파 센타우리 A",
            "④ 베텔게우스"
        ],
        "answer": "② 프록시마 센타우리",
        "reason": "프록시마 센타우리는 지구에서 약 4.24광년 떨어져 있어. 빛의 속도로 이동해도 4년이 넘게 걸리는 거리야.",
        "background": "✨ 우주 배경지식: 프록시마 센타우리는 태양보다 작고 어두운 적색왜성이야. 그림에는 이 별 주위를 도는 행성 프록시마 b도 표현되어 있어."
    },

    # 3번
    {
        "q": "태양 질량의 수십억 배를 훨씬 넘는 엄청난 질량을 가진 것으로 추정되는 초대질량 블랙홀은 무엇일까요?",
        "image": "question3.webp",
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

    # 4번
    {
        "q": "허블과 제임스 웹 우주망원경이 포착한 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 이 거대한 기둥은 주로 무엇으로 이루어져 있을까요?",
        "image": "question4.webp",
        "options": [
            "고온의 플라즈마와 철 입자",
            "액체 메테인과 얼음 결정",
            "차가운 수소 가스와 우주 먼지",
            "산소 가스와 규산염 암석"
        ],
        "answer": "차가운 수소 가스와 우주 먼지",
        "reason": "창조의 기둥은 차가운 가스와 성간 먼지들이 모여 있는 곳으로, 내부에서는 새로운 별들이 태어납니다.",
        "background": "✨ 우주 배경지식: 이 거대한 가스 기둥들의 길이는 수 광년에 이릅니다. 제임스 웹 망원경은 적외선 관측을 통해 두터운 먼지 기둥 내부의 아기 별들을 관측했습니다."
    },

    # 5번
    {
        "q": "지구의 석양은 붉은빛을 띤다. 그렇다면 화성의 석양은 어떤 색일까?",
        "image": "question5_earth.webp",
        "options": [
            "① 붉은색",
            "② 푸른색",
            "③ 초록색",
            "④ 보라색"
        ],
        "answer": "② 푸른색",
        "reason": "화성에서는 대기 중 먼지가 햇빛을 산란시키는 방식이 지구와 달라서, 해가 질 때 태양 주변이 푸른빛으로 보일 수 있어.",
        "background": "✨ 우주 배경지식: NASA의 큐리오시티 탐사선이 화성 표면에서 실제로 촬영한 석양이야. 화성에서는 푸른빛이 태양 주변에 더 가까이 모여 보이는 독특한 현상이 나타나.",
        "mars_image": "https://images-assets.nasa.gov/image/PIA19401/PIA19401~orig.jpg"
    }
]


# 세션 상태
if "answers" not in st.session_state:
    st.session_state.answers = {}

if "selected" not in st.session_state:
    st.session_state.selected = {}


# 문제 카드 출력
def render_question(i):
    item = questions[i]

    with st.container(key=f"question-card-{i}"):

        st.markdown(
            f'<span class="question-tag">문제 {i + 1} / 5</span>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="question-text">{item["q"]}</div>',
            unsafe_allow_html=True
        )

        show_local_image(item["image"], "🔭 천체 이미지")

        selected = st.radio(
            "정답을 선택하세요:",
            item["options"],
            key=f"choice_{i}",
            index=None,
            disabled=i in st.session_state.answers,
            label_visibility="collapsed"
        )

        st.session_state.selected[i] = selected

        if i not in st.session_state.answers:

            if st.button(
                "정답 확인하기",
                key=f"submit_{i}",
                use_container_width=True
            ):

                if selected is None:
                    st.warning("선지를 먼저 선택해 주세요.")

                else:
                    st.session_state.answers[i] = selected
                    st.rerun()

        else:

            if st.session_state.answers[i] == item["answer"]:
                st.success("⭕ 정답입니다!")
            else:
                st.error(
                    f"❌ 정답은 **{item['answer']}**입니다."
                )

            st.markdown("**📖 정답 해설**")
            st.write(item["reason"])

            # 5번만 정답 확인 후 화성 사진 표시
            if i == 4:
                show_mars_image(item["mars_image"])

            st.info(item["background"])


# 3열 x 2행 카드 배치
row1 = st.columns(3, gap="medium")

for col, i in zip(row1, range(3)):
    with col:
        render_question(i)


row2 = st.columns(3, gap="medium")

for col, i in zip(row2, range(3, 5)):
    with col:
        render_question(i)


# 완료 카드
with row2[2]:

    score = sum(
        st.session_state.answers.get(i) == q["answer"]
        for i, q in enumerate(questions)
    )

    completed = len(st.session_state.answers) == len(questions)

    st.markdown(f"""
    <div class="finish-card">
      <div style="font-size:3rem">🏆</div>
      <h2>우주 탐험 완료!</h2>
      <p>{'모든 문제를 해결하셨습니다!' if completed else '모든 문제에 도전해 보세요!'}</p>
      <div style="border:1px solid #4d72d7;border-radius:18px;padding:18px 30px;margin:20px 0;background:#080f2c;">
        <p>최종 획득 점수</p>
        <div class="score">{score} / 5</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button(
        "다시 도전하기 🔄",
        use_container_width=True
    ):

        st.session_state.answers = {}
        st.session_state.selected = {}

        for i in range(5):
            st.session_state.pop(f"choice_{i}", None)

        st.rerun()
