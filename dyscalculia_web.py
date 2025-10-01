import streamlit as st
import random
import math
import google.generativeai as genai

# Configure Gemini AI
try:
    genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")
    gemini_model = genai.GenerativeModel('gemini-pro')
    AI_AVAILABLE = True
except:
    AI_AVAILABLE = False

# App configuration
st.set_page_config(
    page_title="MathMind - Dyscalculia Assistant",
    page_icon="🧮",
    layout="wide"
)

# Initialize session state
if 'progress' not in st.session_state:
    st.session_state.progress = {
        'number_sense': 65,
        'fractions': 40, 
        'real_world_math': 75
    }
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Header
st.title("🧮 MathMind - Dyscalculia Learning Assistant")
st.markdown("---")

# Sidebar for navigation
st.sidebar.title("Navigation")
app_mode = st.sidebar.selectbox("Choose a section:", 
    ["Visual Math", "Number Games", "AI Tutor", "Real World Math", "Progress Tracking"])

# Visual Math Section
if app_mode == "Visual Math":
    st.header("🎨 Visual Math Explorer")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        concept = st.radio("Choose a concept:", 
            ["Fractions", "Multiplication", "Division", "Place Value"])
        
        if st.button("Generate Story"):
            # AI story generation would go here
            st.info("Story generation feature - connect to Gemini API")
    
    with col2:
        if concept == "Fractions":
            st.subheader("🍕 Fractions Visualization")
            st.image("https://via.placeholder.com/400x200/FF6B6B/FFFFFF?text=Pizza+Fractions", 
                    caption="Imagine a pizza cut into equal slices!")
            st.write("**Example:** 3/8 means 3 slices out of 8 total slices")
            
        elif concept == "Multiplication":
            st.subheader("✖️ Multiplication Visualization")
            st.image("https://via.placeholder.com/400x200/4ECDC4/FFFFFF?text=Groups+of+Items", 
                    caption="Multiplication is repeated addition!")
            st.write("**Example:** 3 × 4 = 3 groups of 4 = 12 total")
            
        elif concept == "Division":
            st.subheader("➗ Division Visualization") 
            st.image("https://via.placeholder.com/400x200/45B7D1/FFFFFF?text=Sharing+Equally",
                    caption="Division is sharing equally!")
            st.write("**Example:** 12 ÷ 3 = 4 items per person")
            
        else:
            st.subheader("🔢 Place Value Visualization")
            st.image("https://via.placeholder.com/400x200/96CEB4/FFFFFF?text=Hundreds+Tens+Ones",
                    caption="Numbers are made of hundreds, tens, and ones!")
            st.write("**Example:** 247 = 200 + 40 + 7")

# Number Games Section
elif app_mode == "Number Games":
    st.header("🎮 Number Sense Games")
    
    tab1, tab2 = st.tabs(["Number Order Game", "Estimation Practice"])
    
    with tab1:
        st.subheader("Number Order Game")
        st.write("Click numbers in order from smallest to largest!")
        
        if 'game_numbers' not in st.session_state:
            numbers = random.sample(range(1, 101), 6)
            st.session_state.game_numbers = sorted(numbers)
            st.session_state.display_numbers = random.sample(numbers, len(numbers))
            st.session_state.selected = []
        
        cols = st.columns(6)
        for i, number in enumerate(st.session_state.display_numbers):
            with cols[i]:
                if st.button(str(number), key=f"btn_{i}"):
                    if not st.session_state.selected:
                        if number == st.session_state.game_numbers[0]:
                            st.session_state.selected.append(number)
                            st.session_state.progress['number_sense'] = min(100, 
                                st.session_state.progress['number_sense'] + 2)
                    else:
                        expected = st.session_state.game_numbers[len(st.session_state.selected)]
                        if number == expected:
                            st.session_state.selected.append(number)
                            st.session_state.progress['number_sense'] = min(100,
                                st.session_state.progress['number_sense'] + 2)
        
        if st.button("New Game"):
            del st.session_state.game_numbers
            st.rerun()
    
    with tab2:
        st.subheader("Estimation Practice")
        questions = [
            {"question": "Weight of a backpack", "options": ["1kg", "10kg", "100kg"], "answer": "10kg"},
            {"question": "Height of a door", "options": ["2m", "20m", "200m"], "answer": "2m"},
            {"question": "Population of a city", "options": ["1,000", "100,000", "10,000,000"], "answer": "100,000"}
        ]
        
        if 'estimation_index' not in st.session_state:
            st.session_state.estimation_index = 0
        
        q = questions[st.session_state.estimation_index]
        st.write(f"**{q['question']}** is closest to:")
        
        cols = st.columns(3)
        for i, option in enumerate(q['options']):
            with cols[i]:
                if st.button(option):
                    if option == q['answer']:
                        st.success("✅ Correct! Great estimation!")
                        st.session_state.progress['number_sense'] = min(100,
                            st.session_state.progress['number_sense'] + 5)
                    else:
                        st.error("❌ Try again! Compare to something you know.")
                    
                    st.session_state.estimation_index = (st.session_state.estimation_index + 1) % len(questions)
                    st.rerun()

# AI Tutor Section
elif app_mode == "AI Tutor":
    st.header("🤖 AI Math Tutor")
    
    st.write("Chat with your AI tutor for personalized math help!")
    
    # Display chat history
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.write(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask a math question..."):
        # Add user message to chat
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.write(prompt)
        
        # Generate AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                if AI_AVAILABLE:
                    try:
                        response = gemini_model.generate_content(
                            f"""You are a patient math tutor for students with dyscalculia.
                            Explain this simply: {prompt}
                            
                            Use:
                            - Simple language
                            - Step-by-step breakdown
                            - Visual analogies
                            - Encouraging tone"""
                        )
                        ai_response = response.text
                    except:
                        ai_response = "I'm having trouble connecting. Please check your API key."
                else:
                    ai_response = "AI features require a Gemini API key. Basic help: Try breaking the problem into smaller steps!"
                
                st.write(ai_response)
                st.session_state.chat_history.append({"role": "assistant", "content": ai_response})

# Real World Math Section
elif app_mode == "Real World Math":
    st.header("🌍 Real World Math Problems")
    
    scenarios = [
        {
            "title": "Shopping Budget",
            "problem": "You have $50. Balloons: $8/pack, Streamers: $5/roll, Snacks: $12/tray. Can you buy 2 balloons, 3 streamers, and 2 snacks?",
            "solution": "2×8 + 3×5 + 2×12 = 16 + 15 + 24 = $55 (Over budget by $5)"
        },
        {
            "title": "Pizza Party", 
            "problem": "8 friends, each wants 2 slices. Pizzas have 6 slices and cost $15. How many pizzas needed? Cost?",
            "solution": "Need 16 slices → 3 pizzas (18 slices) → 3×15 = $45"
        }
    ]
    
    if 'scenario_index' not in st.session_state:
        st.session_state.scenario_index = 0
    
    scenario = scenarios[st.session_state.scenario_index]
    
    st.subheader(scenario["title"])
    st.write(scenario["problem"])
    
    if st.button("Show Solution"):
        st.success(scenario["solution"])
        st.session_state.progress['real_world_math'] = min(100,
            st.session_state.progress['real_world_math'] + 10)
    
    if st.button("Next Problem"):
        st.session_state.scenario_index = (st.session_state.scenario_index + 1) % len(scenarios)
        st.rerun()

# Progress Tracking Section
else:
    st.header("📊 Progress Tracking")
    
    st.subheader("Skill Progress")
    for skill, value in st.session_state.progress.items():
        st.write(f"**{skill.replace('_', ' ').title()}:**")
        st.progress(value)
    
    st.subheader("Achievements")
    achievements = [
        "✅ Completed Number Recognition Game",
        "✅ Solved estimation problems", 
        "✅ Understood fractions visually",
        "🔄 Working on multiplication"
    ]
    
    for achievement in achievements:
        st.write(achievement)

# Footer
st.markdown("---")
st.caption("MathMind - AI-Powered Dyscalculia Assistant")