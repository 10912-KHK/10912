


import streamlit as st

# 페이지 레이아웃 설정
st.set_page_config(page_title="우주 천체 탐험 퀴즈", layout="centered")

st.title("🚀 신비로운 우주 천체 탐험 퀴즈")

# 5가지 우주 천체 데이터
quiz_data = [
    {
        "question": "방패자리 방향으로 불타오르는 듯한 붉은빛의 초거성, 태양 반지름의 약 2,150배에 달하는 거대한 체적을 자랑하는 이 별은 무엇일까요? 태양계 중심에 놓는다면 그 표면은 토성 궤도를 넘어설 정도로 압도적인 크기를 가집니다.",
        "image": "https://mblogthumb-phinf.pstatic.net/MjAyNDA2MThfNjUg/MDAxNzE4Njg5MTU0MjU4.Vz110f47LeoErFjCBw3AKFh7oVI862wf2pCm88Gdmtgg.yqz0u8PEg5cTDBglo6uKK94-MEguVOgjIMBXVKDFdD0g.JPEG/3.jpg?type=w800",
        "options": ["베텔게우스", "안타레스", "스테파니손 2-18", "VY 캔이스 마요리스"],
        "answer": "스테파니손 2-18",
        "reason": "스테파니손 2-18은 현재 인류가 관측한 가장 거대한 항성 순위 최상위권에 위치한 초거성입니다.",
        "background": "✨ **우주 배경지식:** 이 별의 부피는 태양의 약 100억 배에 달합니다. 빛의 속도(초속 30만km)로 이 별의 둘레를 한 바퀴 도는 데만 무려 8.7시간이 걸립니다. (태양은 단 14.5초가 걸립니다.) 현재는 두터운 우주 먼지에 가려져 있어 적외선 망원경을 통해 그 압도적인 위용을 자세히 관측하고 있습니다."
    },
    
    {
        "question": "안드로메다 은하(M31)는 우리 은하와 비슷한 나선 은하이지만, 허블 우주망원경의 관측을 통해 은하 외곽을 둘러싼 거대한 별의 헤일로(은하 헤일로)가 발견되었습니다. 이 헤일로의 형성과 관련이 깊은 현상은 무엇일까요?",
        "image": "https://images-assets.nasa.gov/image/PIA04921/PIA04921~orig.jpg",
        "options": [
            "은하 중심의 초대질량 블랙홀이 주변 별을 모두 끌어당기는 현상",
            "작은 은하들이 안드로메다 은하에 흡수되면서 별과 잔해가 퍼지는 현상",
            "은하 내부의 별들이 모두 초신성 폭발을 일으키는 현상",
            "은하가 회전하면서 모든 별이 은하 밖으로 방출되는 현상"
        ],
        {
        "answer": "작은 은하들이 안드로메다 은하에 흡수되면서 별과 잔해가 퍼지는 현상",
        "reason": "안드로메다 은하 주변의 거대한 헤일로는 과거 작은 은하들이 병합되는 과정에서 남긴 별과 잔해들이 쌓여 형성된 것으로 이해할 수 있습니다.",
        "background": "✨ **우주 배경지식:** 은하들은 독립적으로 존재하는 것이 아니라 중력에 의해 서로 영향을 주고받습니다. 작은 은하가 큰 은하에 흡수되는 은하 병합(Galactic Merger)은 은하의 구조와 진화에 중요한 영향을 미칩니다. 안드로메다 은하 주변에서도 과거 은하 병합의 흔적이 관측됩니다."
    },
    {
        "question": "태양 질량의 약 660억 배라는 상상을 초월하는 초거대 질량을 가졌으며, 사방으로 강력한 에너지를 토해내며 우주 최고 순위를 다투는 초대질량 블랙홀은 무엇일까요?",
        "image": "https://upload.wikimedia.org/wikipedia/commons/c/c8/Ton618.png",
        "options": ["궁수자리 A*", "M87 블랙홀", "시그너스 X-1", "TON 618"],
        "answer": "TON 618",
        "reason": "TON 618은 매우 거대한 질량을 가진 초대질량 블랙홀입니다.",
        "background": "✨ **우주 배경지식:** TON 618은 블랙홀 주변의 가스가 강한 빛을 내뿜는 퀘이사 형태로 발견되었습니다. 중심부 블랙홀의 규모는 상상을 초월할 정도로 거대합니다."
    },
    {
        "question": "허블과 제임스 웹 우주망원경이 포착한 가장 경이로운 우주 풍경 중 하나인 '창조의 기둥(Pillars of Creation)'입니다. 독수리 성운(M16) 내부에 위치한 이 가스 기둥은 지구로부터 약 6,500광년 떨어져 있습니다. 주로 어떤 성분으로 이루어져 있을까요?",
        "image": "https://images-assets.nasa.gov/image/PIA04200/PIA04200~orig.jpg",
        "options": ["고온의 플라즈마와 철 입자", "액체 메테인과 얼음 결정", "차가운 수소 가스와 우주 먼지", "산소 가스와 규산염 암석"],
        "answer": "차가운 수소 가스와 우주 먼지",
        "reason": "창조의 기둥은 차가운 가스와 성간 먼지들이 중력으로 뭉치며 끊임없이 아기 별들이 태어나는 요람입니다.",
        "background": "✨ **우주 배경지식:** 이 거대한 가스 기둥들의 길이는 수 광년에 이릅니다. 기둥 내부의 밀도가 높은 곳에서는 중력에 의해 가스가 뭉치면서 새로운 별들이 계속해서 태어나고 있습니다. 제임스 웹 망원경은 적외선 카메라를 이용해 두터운 먼지 기둥 내부의 아기 별들을 관측했습니다."
    },
    {
        "question": "토성의 가장 큰 위성이자 태양계에서 두꺼운 대기를 가진 몇 안 되는 위성 중 하나인 이 천체는 놀랍게도 지표에 거대한 호수와 바다를 가지고 있습니다. 이 호수와 바다를 채우고 있는 액체의 주성분은 무엇일까요?",
        "image": "https://science.nasa.gov/wp-content/uploads/2023/09/PIA06081.jpg",
        "options": ["액체 상태의 물", "액체 메테인과 에테인", "액체 암모니아", "용융된 규산염"],
        "answer": "액체 메테인과 에테인",
        "reason": "타이탄은 극도로 낮은 표면 온도 때문에 물 대신 메테인과 에테인이 액체 상태로 존재할 수 있습니다.",
        "background": "✨ **우주 배경지식:** 타이탄은 토성의 가장 큰 위성이며, 지구처럼 강, 호수, 바다, 비가 존재하는 독특한 천체입니다. 다만 지구의 물 순환과 달리 메테인과 에테인이 순환하는 메테인 순환 시스템을 가지고 있습니다. NASA의 카시니 탐사선은 타이탄 북극 부근에서 거대한 액체 탄화수소 호수와 바다를 관측했습니다. 특히 크라켄 마레(Kraken Mare)는 타이탄에서 가장 큰 바다입니다."
    }
]

# 시스템 변수 초기화
if "game_state" not in st.session_state:
    st.session_state.game_state = {
        "current_idx": 0,
        "score": 0,
        "submitted": False,
        "scored_questions": set()
    }

state = st.session_state.game_state
idx = state["current_idx"]

# 게임 진행 구문
if idx < len(quiz_data):
    current = quiz_data[idx]

    st.subheader(f"🎵 문제 {idx + 1} / {len(quiz_data)}")
    st.write(current["question"])

    choice = st.radio(
        "정답을 선택하세요:",
        current["options"],
        key=f"radio_{idx}",
        disabled=state["submitted"]
    )

    if not state["submitted"]:
        if st.button("정답 확인하기", key=f"submit_{idx}"):
            state["submitted"] = True

            if choice == current["answer"]:
                if idx not in state["scored_questions"]:
                    state["score"] += 1
                    state["scored_questions"].add(idx)

            st.rerun()

    if state["submitted"]:

        if choice == current["answer"]:
            st.success(f"⭕ **정답입니다!** \n\n {current['reason']}")
        else:
            st.error(
                f"❌ **오답입니다!** 정답은 **[{current['answer']}]** 입니다. \n\n {current['reason']}"
            )

        st.divider()

        # 이미지 출력 및 오류 처리
        try:
            st.image(
                current["image"],
                caption=f"📷 {current['answer']} 관련 이미지",
                use_container_width=True
            )
        except Exception:
            st.warning("이미지를 불러오지 못했습니다. 인터넷 연결이나 이미지 주소를 확인해 주세요.")

        st.info(current["background"])
        st.divider()

        if st.button("다음 문제로 이동 ➡️", key=f"next_{idx}"):
            state["current_idx"] += 1
            state["submitted"] = False
            st.rerun()

# 모든 문제 완료
else:
    st.balloons()

    st.success("🌌 우주 탐험 완료! 모든 문제를 해결하셨습니다.")

    st.metric(
        label="최종 획득 점수",
        value=f"{state['score']} / {len(quiz_data)}"
    )

    if st.button("다시 도전하기 🔄"):
        st.session_state.game_state = {
            "current_idx": 0,
            "score": 0,
            "submitted": False,
            "scored_questions": set()
        }
        st.rerun()
