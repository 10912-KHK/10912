import streamlit as st
import requests
from PIL import Image
from io import BytesIO
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

st.set_page_config(
    page_title="우주 천체 탐험 퀴즈",
    layout="wide"
)

# ---------------- 디자인 ----------------

st.markdown("""
<style>
.stApp {
    background:
      radial-gradient(circle at 15% 15%, rgba(73,45,135,.45), transparent 28%),
      radial-gradient(circle at 85% 20%, rgba(20,83,150,.35), transparent 30%),
      linear-gradient(145deg, #05091c, #101238 52%, #070b20);
    color: #ffffff !important;
}

.block-container {
    max-width: 1500px;
    padding-top: 1rem;
}

h1 {
    text-align: center;
    color: #ffffff !important;
    font-weight: 900 !important;
}

.subtitle {
    text-align: center;
    color: #d9e5ff !important;
    margin-bottom: 25px;
    font-size: 18px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #111a35 !important;
    border: 2px solid #6654db !important;
    border-radius: 18px !important;
    padding: 12px !important;
}

[data-testid="stVerticalBlockBorderWrapper"] p,
[data-testid="stVerticalBlockBorderWrapper"] label,
[data-testid="stVerticalBlockBorderWrapper"] h1,
[data-testid="stVerticalBlockBorderWrapper"] h2,
[data-testid="stVerticalBlockBorderWrapper"] h3,
[data-testid="stVerticalBlockBorderWrapper"] h4,
[data-testid="stVerticalBlockBorderWrapper"] span,
[data-testid="stVerticalBlockBorderWrapper"] li {
    color: #ffffff !important;
}

.question-tag {
    display: inline-block;
    background: linear-gradient(90deg,#5127a8,#5144d8);
    color: #ffffff !important;
    border-radius: 20px;
    padding: 5px 13px;
    font-weight: 800;
    margin-bottom: 8px;
}

.question-text {
    color: #ffffff !important;
    font-size: 16px;
    font-weight: 750;
    line-height: 1.5;
    min-height: 75px;
}

[data-testid="stRadio"] label,
[data-testid="stRadio"] label p,
[data-testid="stRadio"] label span,
[data-testid="stRadio"] label div {
    color: #ffffff !important;
}

.stButton > button {
    background: linear-gradient(90deg,#1678e8,#2675d9) !important;
    color: #ffffff !important;
    border: 0 !important;
    border-radius: 24px !important;
    font-weight: 800 !important;
    min-height: 42px;
}

.stButton > button p,
.stButton > button span {
    color: #ffffff !important;
}

.explanation-title {
    color: #ffffff !important;
    font-weight: 800;
    font-size: 20px;
}

.explanation-text {
    color: #ffffff !important;
    line-height: 1.7;
    font-size: 15px;
}

[data-testid="stAlert"] {
    color: #17172b !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div,
[data-testid="stAlert"] * {
    color: #17172b !important;
}

.finish-card {
    min-height: 350px;
    border: 2px solid #7757e9;
    border-radius: 18px;
    padding: 25px 15px;
    text-align: center;
    color: #ffffff !important;
    background: radial-gradient(circle at 50% 30%, #292c69, #090f2d 72%);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.finish-card h2,
.finish-card p,
.finish-card div,
.finish-card span {
    color: #ffffff !important;
}

.finish-card h2 {
    color: #ffe27a !important;
}

.score {
    font-size: 42px;
    color: #ffdc62 !important;
    font-weight: 900;
}

.stage-title {
    text-align: center;
    color: #ffe27a !important;
    font-size: 25px;
    font-weight: 900;
    margin: 15px 0 25px 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 🚀 신비로운 우주 천체 탐험 퀴즈")
st.markdown(
    '<div class="subtitle">우주의 놀라운 비밀을 맞혀보세요!</div>',
    unsafe_allow_html=True
)


# ---------------- 이미지 로딩 ----------------

session = requests.Session()

retry = Retry(
    total=4,
    connect=4,
    read=4,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

session.mount(
    "https://",
    HTTPAdapter(max_retries=retry)
)


@st.cache_data(ttl=86400, show_spinner=False)
def get_image_data(urls):

    errors = []

    for image_url in urls:
        try:
            response = session.get(
                image_url,
                timeout=(10, 30),
                headers={
                    "User-Agent": "Mozilla/5.0",
                    "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8"
                }
            )

            response.raise_for_status()

            image = Image.open(
                BytesIO(response.content)
            )

            image.verify()

            return response.content

        except Exception as e:
            errors.append(
                f"{image_url}: {str(e)}"
            )

    raise RuntimeError("\n".join(errors))


def show_image(url, fallback_url=None, caption="🔭 천체 이미지"):

    urls = tuple(
        u for u in [url, fallback_url] if u
    )

    try:
        image_data = get_image_data(urls)

        image = Image.open(
            BytesIO(image_data)
        ).convert("RGB")

        st.image(
            image,
            caption=caption,
            use_container_width=True
        )

    except Exception:
        st.warning("사진을 불러오지 못했습니다.")


# ---------------- 퀴즈 데이터 ----------------

questions = [

    # 1번 - 천왕성
    {
        "q": "태양계에서 마치 옆으로 누운 채 자전하는 행성은?",
        "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Uranus2.jpg",
        "options": [
            "① 해왕성",
            "② 천왕성",
            "③ 토성",
            "④ 금성"
        ],
        "answer": "② 천왕성",
        "reason": "천왕성은 자전축이 약 98도 기울어져 있어 마치 옆으로 누운 채 구르는 것처럼 자전합니다.",
        "background": "✨ 우주 배경지식: 천왕성은 다른 행성들과 달리 자전축이 크게 기울어져 있어 계절 변화도 매우 독특합니다."
    },

    # 2번 - 목성의 대적점
    {
        "q": "목성 표면의 거대한 붉은 점은 무엇일까?",
        "image": "https://assets.science.nasa.gov/dynamicimage/assets/science/psd/photojournal/pia/pia23/pia23606/PIA23606.jpg",
        "options": [
            "① 거대한 화산",
            "② 바다",
            "③ 거대한 폭풍",
            "④ 불타는 대륙"
        ],
        "answer": "③ 거대한 폭풍",
        "reason": "목성의 대적점은 거대한 폭풍입니다. 지구보다도 큰 규모의 소용돌이가 오랫동안 관측되고 있습니다.",
        "background": "✨ 우주 배경지식: 대적점은 수백 년 동안 관측되어 온 목성의 대표적인 특징입니다. 다만 그 크기는 시간이 지나면서 조금씩 변하고 있습니다."
    },

    # 3번 - 금성
    {
        "q": "태양계에서 수성보다 태양에서 멀리 있지만, 표면 온도는 더 높은 행성은?",
        "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Venus_from_Mariner_10.jpg",
        "options": [
            "① 수성",
            "② 금성",
            "③ 화성",
            "④ 목성"
        ],
        "answer": "② 금성",
        "reason": "금성은 두꺼운 이산화탄소 대기가 열을 가두는 강한 온실효과 때문에 태양계에서 표면 온도가 가장 높은 행성입니다.",
        "background": "✨ 우주 배경지식: 금성의 표면 온도는 약 465℃에 이릅니다. 태양에 더 가까운 수성보다도 뜨겁다는 사실이 놀랍죠!"
    },

    # 4번 - 토성의 육각형
    {
        "q": "토성의 북극에서 발견된 놀라운 구름 구조의 모양은?",
        "image": "https://assets.science.nasa.gov/dynamicimage/assets/science/psd/photojournal/pia/pia10/pia10583/PIA10583.jpg",
        "options": [
            "① 완벽한 원",
            "② 정삼각형",
            "③ 육각형",
            "④ 나선형"
        ],
        "answer": "③ 육각형",
        "reason": "토성의 북극에는 거대한 육각형 모양의 구름 구조가 존재합니다. 이는 대기에서 발생하는 특이한 파동과 흐름으로 형성된 것으로 알려져 있습니다.",
        "background": "✨ 우주 배경지식: 토성의 육각형은 매우 거대한 규모로, 지구가 여러 개 들어갈 정도의 크기입니다. 자연적으로 만들어진 육각형이라는 점이 정말 독특합니다."
    },

    # 5번 - 중성자별
    {
        "q": "도시 하나 정도의 크기인데 태양보다 훨씬 무거운 별의 잔해는?",
        "image": "https://assets.science.nasa.gov/dynamicimage/assets/science/psd/photojournal/pia/pia23/pia23863/PIA23863.jpg",
        "options": [
            "① 백색왜성",
            "② 중성자별",
            "③ 적색왜성",
            "④ 갈색왜성"
        ],
        "answer": "② 중성자별",
        "reason": "중성자별은 무거운 별이 초신성 폭발을 일으킨 뒤 남는 매우 밀도가 높은 천체입니다. 지름은 보통 약 20km 정도지만 질량은 태양과 비슷하거나 더 큽니다.",
        "background": "✨ 우주 배경지식: 중성자별의 물질은 아주 작은 부피에 엄청난 질량이 모여 있을 정도로 밀도가 높습니다."
    },

    # 6번 - 스테파니손 2-18
    {
        "q": "방패자리 방향에 있는 거대한 붉은 초거성입니다. 태양계 중심에 놓는다면 표면이 토성 궤도 부근까지 뻗을 수 있을 정도로 거대한 이 별은 무엇일까요?",
        "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Stephenson_2-18_and_its_surroundings.png",
        "options": [
            "베텔게우스",
            "안타레스",
            "스테파니손 2-18",
            "VY 캔니스 마요리스"
        ],
        "answer": "스테파니손 2-18",
        "reason": "스테파니손 2-18은 관측된 별 중 가장 거대한 별 후보로 꼽히는 붉은 초거성입니다. 다만 크기 추정에는 불확실성이 있습니다.",
        "background": "✨ 우주 배경지식: 이 별은 너무 멀리 떨어져 있어 표면을 직접 촬영할 수 없습니다. 사진은 적외선 관측으로 포착한 주변 모습입니다."
    },

    # 7번 - 프록시마 센타우리
    {
        "q": "태양을 제외하고 지구에서 가장 가까운 별은 무엇일까?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Artist%27s_impression_of_the_planet_orbiting_Proxima_Centauri.jpg",
        "fallback": "https://commons.wikimedia.org/wiki/Special:FilePath/Artist%27s_impression_of_the_planet_orbiting_Proxima_Centauri.jpg",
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

    # 8번 - TON 618
    {
        "q": "태양 질량의 수십억 배를 훨씬 넘는 엄청난 질량을 가진 것으로 추정되는 초대질량 블랙홀은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Ton618.png",
        "options": [
            "궁수자리 A*",
            "타이탄",
            "시그너스 X-1",
            "TON 618"
        ],
        "answer": "TON 618",
        "reason": "TON 618은 매우 거대한 질량을 가진 초대질량 블랙홀입니다.",
        "background": "✨ 우주 배경지식: TON 618은 블랙홀 주변의 가스가 강한 빛을 내뿜는 퀘이사 형태로 발견되었습니다. 블랙홀 자체는 빛을 내지 않지만 주변 물질은 매우 밝게 빛날 수 있습니다."
    },

    # 9번 - 창조의 기둥
    {
        "q": "허블과 제임스 웹 우주망원경이 포착한 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 이 거대한 기둥은 주로 무엇으로 이루어져 있을까요?",
        "image": "https://images-assets.nasa.gov/image/PIA04200/PIA04200~orig.jpg",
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

    # 10번 - 화성 석양
    {
        "q": "지구의 석양은 붉은빛을 띤다. 그렇다면 화성의 석양은 어떤 색일까?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Sunset_from_Internation_space_station.jpg/1280px-Sunset_from_Internation_space_station.jpg",
        "fallback": "https://commons.wikimedia.org/wiki/Special:FilePath/Sunset_from_Internation_space_station.jpg",
        "options": [
            "① 붉은색",
            "② 푸른색",
            "③ 초록색",
            "④ 보라색"
        ],
        "answer": "② 푸른색",
        "reason": "화성에서는 대기 중 먼지가 햇빛을 산란시키는 방식이 지구와 달라서, 해가 질 때 태양 주변이 푸른빛으로 보일 수 있어.",
        "background": "✨ 우주 배경지식: NASA의 큐리오시티 탐사선이 화성 표면에서 실제로 촬영한 석양이야. 화성에서는 푸른빛이 태양 주변에 더 가까이 모여 보이는 독특한 현상이 나타나.",
        "mars_image": "https://images-assets.nasa.gov/image/PIA19400/PIA19400~orig.jpg",
        "mars_fallback": "https://commons.wikimedia.org/wiki/Special:FilePath/PIA19400-MarsCuriosityRover-GaleCrater-Sunset-20150415.jpg"
    }
]


# ---------------- 세션 상태 ----------------

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if "quiz_round" not in st.session_state:
    st.session_state.quiz_round = 0

if "quiz_page" not in st.session_state:
    st.session_state.quiz_page = 0


# ---------------- 답안 저장 ----------------

def choice_key(i):
    return f"choice_{st.session_state.quiz_round}_{i}"


def answer_key(i):
    return f"saved_answer_{st.session_state.quiz_round}_{i}"


def save_answer(i):
    """
    라디오에서 선택한 숫자 인덱스를 별도로 저장한다.
    """
    selected = st.session_state.get(choice_key(i))

    st.session_state[answer_key(i)] = selected


def get_answer_index(i):
    """
    저장된 답안을 숫자 인덱스로 반환한다.
    이전 버전에서 저장된 문자열도 호환한다.
    """
    selected = st.session_state.get(answer_key(i))

    if selected is None:
        return None

    options = questions[i]["options"]

    if isinstance(selected, int):
        if 0 <= selected < len(options):
            return selected

    if isinstance(selected, str):
        if selected in options:
            return options.index(selected)

        try:
            index = int(selected)
            if 0 <= index < len(options):
                return index
        except ValueError:
            pass

    return None


def is_correct(i):

    selected_index = get_answer_index(i)

    if selected_index is None:
        return False

    correct_index = questions[i]["options"].index(
        questions[i]["answer"]
    )

    return selected_index == correct_index


# ---------------- 문제 카드 ----------------

def render_question(i):

    item = questions[i]

    with st.container(border=True):

        st.markdown(
            f'<span class="question-tag">문제 {i + 1} / 10</span>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="question-text">{item["q"]}</div>',
            unsafe_allow_html=True
        )

        show_image(
            item["image"],
            item.get("fallback")
        )

        saved_index = get_answer_index(i)

        selected_index = st.radio(
            "정답을 선택하세요:",
            options=list(range(len(item["options"]))),
            format_func=lambda x: item["options"][x],
            key=choice_key(i),
            index=saved_index,
            disabled=st.session_state.submitted,
            label_visibility="collapsed",
            on_change=save_answer,
            args=(i,)
        )

        # 최종 제출 후에만 정답과 해설 공개
        if st.session_state.submitted:

            if is_correct(i):
                st.success("⭕ 정답입니다!")
            else:
                st.error(
                    f"❌ 오답입니다. 정답은 {item['answer']}입니다."
                )

            st.markdown(
                '<div class="explanation-title">📖 정답 해설</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f'<div class="explanation-text">{item["reason"]}</div>',
                unsafe_allow_html=True
            )

            # 10번 해설에만 화성 석양 표시
            if i == 9:
                show_image(
                    item["mars_image"],
                    item.get("mars_fallback"),
                    caption="🔵 화성의 실제 푸른 석양"
                )

            st.info(item["background"])


# ---------------- 문제 배치 ----------------

def render_question_group(start, end):

    indexes = list(range(start, end))

    for row_start in range(0, len(indexes), 3):

        row_indexes = indexes[row_start:row_start + 3]
        cols = st.columns(3, gap="medium")

        for col, i in zip(cols, row_indexes):
            with col:
                render_question(i)


# ---------------- 현재 단계 ----------------

if not st.session_state.submitted:

    if st.session_state.quiz_page == 0:

        st.markdown(
            '<div class="stage-title">🌌 1단계 · 우주 상식 탐험 (1~5번)</div>',
            unsafe_allow_html=True
        )

        render_question_group(0, 5)

        first_selected = all(
            get_answer_index(i) is not None
            for i in range(5)
        )

        st.markdown("---")

        st.markdown(
            "<h3 style='text-align:center;color:white;'>첫 번째 탐험 완료!</h3>",
            unsafe_allow_html=True
        )

        if st.button(
            "다음 단계로 이동하기 ➜",
            use_container_width=True,
            disabled=not first_selected
        ):
            st.session_state.quiz_page = 1
            st.rerun()

        if not first_selected:
            st.caption(
                "1~5번 문제의 선지를 모두 선택하면 다음 단계로 넘어갈 수 있습니다."
            )

    else:

        st.markdown(
            '<div class="stage-title">🚀 2단계 · 심화 우주 탐험 (6~10번)</div>',
            unsafe_allow_html=True
        )

        render_question_group(5, 10)

        second_selected = all(
            get_answer_index(i) is not None
            for i in range(5, 10)
        )

        st.markdown("---")

        st.markdown(
            "<h3 style='text-align:center;color:white;'>마지막 탐험!</h3>",
            unsafe_allow_html=True
        )

        if st.button(
            "최종 정답 확인하기 🚀",
            use_container_width=True,
            disabled=not second_selected
        ):
            st.session_state.submitted = True
            st.rerun()

        if not second_selected:
            st.caption(
                "6~10번 문제의 선지를 모두 선택하면 최종 제출할 수 있습니다."
            )


# ---------------- 최종 결과 ----------------

else:

    st.markdown(
        '<div class="stage-title">🏆 최종 결과 및 전체 해설</div>',
        unsafe_allow_html=True
    )

    score = sum(
        is_correct(i)
        for i in range(10)
    )

    st.markdown(f"""
    <div class="finish-card">
        <div style="font-size:3rem">🏆</div>
        <h2>우주 탐험 완료!</h2>
        <p>10문제의 모든 채점이 끝났습니다!</p>
        <div style="
            border:1px solid #4d72d7;
            border-radius:18px;
            padding:18px 30px;
            margin:20px 0;
            background:#080f2c;
        ">
            <p style="color:white">최종 획득 점수</p>
            <div class="score">{score} / 10</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # 1~10번 전체 문제와 해설 공개
    render_question_group(0, 10)

    st.markdown("---")

    if st.button(
        "처음부터 다시 도전하기 🔄",
        use_container_width=True
    ):

        st.session_state.submitted = False
        st.session_state.quiz_page = 0
        st.session_state.quiz_round += 1

        st.rerun()
