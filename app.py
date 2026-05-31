import streamlit as st

st.set_page_config(page_title="Astra Global AI SaaS", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "language" not in st.session_state:
    st.session_state.language = "English"
if "region" not in st.session_state:
    st.session_state.region = "Global"
if "mode" not in st.session_state:
    st.session_state.mode = "General Problem Solving"


def build_solution_prompt(user_problem: str) -> str:
    return (
        f"You are Astra Global AI, a SaaS assistant helping people worldwide. "
        f"Answer in {st.session_state.language}. "
        f"Context region: {st.session_state.region}. "
        f"Mode: {st.session_state.mode}. "
        f"User problem: {user_problem}. "
        "Give a practical, step-by-step solution with empathy and clear actions."
    )


def generate_demo_solution(user_problem: str) -> str:
    return (
        f"I understand your challenge: '{user_problem}'.\n\n"
        "Here is a practical plan you can start today:\n"
        "1) Clarify your goal in one sentence.\n"
        "2) Break the issue into 3 smaller tasks.\n"
        "3) Start with the easiest task and complete it in 25 minutes.\n"
        "4) Ask for support from local experts or trusted people if needed.\n"
        "5) Review results at the end of the day and adjust tomorrow's plan.\n\n"
        "If you want, I can create a personalized plan by country, language, and budget."
    )


st.markdown(
    """
<style>
    .stApp { background: linear-gradient(180deg, #0f1117 0%, #111827 100%); color: #f3f4f6; }
    .brand-title { text-align: center; font-size: 34px; font-weight: 800; margin-bottom: 0; }
    .brand-sub { text-align: center; font-size: 14px; opacity: 0.8; margin-top: -4px; }
    .feature-card {
        border: 1px solid #2b3240;
        border-radius: 16px;
        padding: 14px;
        background: rgba(17, 24, 39, 0.75);
        margin-bottom: 10px;
    }
    .chat-wrap {
        border: 1px solid #2b3240;
        border-radius: 18px;
        padding: 12px;
        background: rgba(15, 23, 42, 0.72);
    }
</style>
""",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.title("Astra Global AI")
    st.caption("SaaS assistant for real-world problems")

    st.session_state.language = st.selectbox(
        "Response language",
        ["English", "Spanish", "French", "Arabic", "Hindi", "Portuguese"],
        index=["English", "Spanish", "French", "Arabic", "Hindi", "Portuguese"].index(st.session_state.language),
    )
    st.session_state.region = st.selectbox(
        "Region",
        ["Global", "North America", "South America", "Europe", "Africa", "Asia", "Middle East", "Oceania"],
        index=["Global", "North America", "South America", "Europe", "Africa", "Asia", "Middle East", "Oceania"].index(st.session_state.region),
    )
    st.session_state.mode = st.selectbox(
        "Support mode",
        ["General Problem Solving", "Education", "Health Guidance", "Career", "Business", "Mental Wellness"],
        index=[
            "General Problem Solving",
            "Education",
            "Health Guidance",
            "Career",
            "Business",
            "Mental Wellness",
        ].index(st.session_state.mode),
    )

    st.markdown("---")
    st.markdown("### SaaS plans")
    st.markdown("- **Free**: Basic guidance")
    st.markdown("- **Pro**: Personalized action plans")
    st.markdown("- **Enterprise**: Team dashboards + API")

st.markdown("<p class='brand-title'>Astra Global AI</p>", unsafe_allow_html=True)
st.markdown(
    "<p class='brand-sub'>Helping people worldwide solve everyday problems with practical AI support.</p>",
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("<div class='feature-card'><b>🌍 Multi-region</b><br/>Localized guidance by region and context.</div>", unsafe_allow_html=True)
with c2:
    st.markdown("<div class='feature-card'><b>🗣️ Multi-language</b><br/>Support in major global languages.</div>", unsafe_allow_html=True)
with c3:
    st.markdown("<div class='feature-card'><b>🧭 Action plans</b><br/>Step-by-step solutions you can apply now.</div>", unsafe_allow_html=True)

st.markdown("<div class='chat-wrap'>", unsafe_allow_html=True)
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

problem = st.chat_input("Describe your problem and I will help with a step-by-step plan...")
if problem:
    st.session_state.messages.append({"role": "user", "content": problem})

    internal_prompt = build_solution_prompt(problem)
    solution = generate_demo_solution(problem)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": solution
            + "\n\n---\n"
            + "**(Demo mode)** Connect this UI to your preferred LLM API for production SaaS responses."
            + f"\n\nPrompt prepared:\n`{internal_prompt}`",
        }
    )
    st.rerun()

st.markdown("</div>", unsafe_allow_html=True)
