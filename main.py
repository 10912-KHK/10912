
import streamlit as st
import requests
from PIL import Image
from io import BytesIO

# 페이지 설정
st.set_page_config(
    page_title="우주 천체 탐험 퀴즈",
    layout="centered"
)

st.title("🚀 신비로운 우주 천체 탐험 퀴즈")
st.caption("우주의 놀라운 비밀을 맞혀보세요!")


# 이미지 출력 함수
def show_image(url, caption, fallback_url=None):
    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        img = Image.open(BytesIO(response.content))
        img.verify()

        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

        img = Image.open(BytesIO(response.content)).convert("RGB")

        st.image(
            img,
            caption=caption,
            use_container_width=True
        )

    except Exception:
        # 대체 이미지가 있으면 사용
        if fallback_url:
            try:
                response = requests.get(
                    fallback_url,
                    timeout=15,
                    headers={"User-Agent": "Mozilla/5.0"}
                )
                response.raise_for_status()

                img = Image.open(
                    BytesIO(response.content)
                ).convert("RGB")

                st.image(
                    img,
                    caption=caption,
                    use_container_width=True
                )
                return

            except Exception:
                pass

        st.warning("이미지를 불러오지 못했습니다.")
        st.markdown(f"[사진 원본 보기]({url})")


# 퀴즈 데이터
quiz_data = [

    # 1번
    {
        "question": "방패자리 방향에 있는 거대한 붉은 초거성입니다. 태양계 중심에 놓는다면 표면이 토성 궤도 부근까지 뻗을 수 있을 정도로 거대한 이 별은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/5f/Stephenson_2-18_and_its_surroundings.png/1280px-Stephenson_2-18_and_its_surroundings.png",
        "fallback": "https://commons.wikimedia.org/wiki/Special:FilePath/Stephenson_2-18_and_its_surroundings.png",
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

    # 2번
    {
        "question": "태양을 제외하고 지구에서 가장 가까운 별은 무엇일까?",
        "image": "https://commons.wikimedia.org/wiki/Special:FilePath/Artist%27s_impression_of_the_planet_orbiting_Proxima_Centauri.jpg",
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
        "question": "태양 질량의 수십억 배를 훨씬 넘는 엄청난 질량을 가진 것으로 추정되는 초대질량 블랙홀은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Ton618.png",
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
        "question": "허블과 제임스 웹 우주망원경이 포착한 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 이 거대한 기둥은 주로 무엇으로 이루어져 있을까요?",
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

    # 5번 - 마지막 문제
    {
        "question": "지구의 석양은 붉은빛을 띤다. 그렇다면 화성의 석양은 어떤 색일까?",

        # 문제 화면: 지구의 석양
        "image": "https://assets.science.nasa.gov/dynamicimage/assets/science/esd/eo/images/imagerecords/44000/44267/ISS023-E-57948_lrg.jpg?fit=clip&h=1200&w=1920",

        # 정답 확인 후 해설 화면: 화성의 석양
        "explanation_image": "https://images-assets.nasa.gov/image/PIA19401/PIA19401~orig.jpg",

        "options": [
            "① 붉은색",
            "② 푸른색",
            "③ 초록색",
            "④ 보라색"
        ],
        "answer": "② 푸른색",
        "reason": "화성에서는 대기 중 먼지가 햇빛을 산란시키는 방식이 지구와 달라서, 해가 질 때 태양 주변이 푸른빛으로 보일 수 있어.",
        "background": "✨ 우주 배경지식: NASA의 큐리오시티 탐사선이 화성 표면에서 실제로 촬영한 석양이야. 화성에서는 푸른빛이 태양 주변에 더 가까이 모여 보이는 독특한 현상이 나타나."
    }
]


# 세션 상태 초기화
if "game_state" not in st.session_state:
    st.session_state.game_state = {
        "current_idx": 0,
        "score": 0,
        "submitted": False,
        "scored_questions": set()
    }

state = st.session_state.game_state
idx = state["current_idx"]


# 퀴즈 진행
if idx < len(quiz_data):

    current = quiz_data[idx]

    st.divider()
    st.subheader(f"🚀 문제 {idx + 1} / {len(quiz_data)}")

    # 문제 설명
    st.markdown(f"### {current['question']}")

    # 문제 사진
    show_image(
        current["image"],
        "🔭 천체 이미지",
        current.get("fallback")
    )

    st.divider()

    # 선택지
    choice = st.radio(
        "정답을 선택하세요:",
        current["options"],
        key=f"radio_{idx}",
        disabled=state["submitted"]
    )

    # 정답 확인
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

    # 정답 확인 후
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

        # 5번에서만 해설용 화성 사진 출력
        if current.get("explanation_image"):
            show_image(
                current["explanation_image"],
                "🔴 화성의 푸른 석양"
            )

        st.info(current["background"])

        st.divider()

        # 다음 문제
        if st.button(
            "다음 문제로 이동 ➡️",
            key=f"next_{idx}",
            use_container_width=True
        ):

            state["current_idx"] += 1
            state["submitted"] = False

            st.rerun()


# 모든 문제 완료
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
