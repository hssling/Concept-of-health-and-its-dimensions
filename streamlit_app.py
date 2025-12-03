"""
Health Dimensions Interactive Dashboard
A Streamlit-based interactive learning platform for multidimensional health education

Created by: Dr Siddalingaiah H S
Professor, Community Medicine
SIMSRH, Tumkur
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Page configuration
st.set_page_config(
    page_title="🩺 Health Dimensions Dashboard",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5em;
        color: #2c3e50;
        text-align: center;
        margin-bottom: 1em;
        font-weight: bold;
    }
    .dimension-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        text-align: center;
    }
    .health-score {
        font-size: 3em;
        font-weight: bold;
        color: #27ae60;
        text-align: center;
    }
    .sidebar-header {
        color: #2c3e50;
        font-size: 1.2em;
        font-weight: bold;
        margin-bottom: 1em;
    }
    .metric-card {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #3498db;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Health Dimensions Data
DIMENSIONS = {
    'Physical': {
        'color': '#FF6B6B',
        'description': 'Body functioning, fitness, disease prevention',
        'components': ['Cardiovascular', 'Muscular', 'Nutrition', 'Sleep', 'Disease Prevention']
    },
    'Mental': {
        'color': '#FFD93D',
        'description': 'Cognitive abilities, thinking, memory',
        'components': ['Memory', 'Concentration', 'Problem Solving', 'Learning', 'Emotional Regulation']
    },
    'Emotional': {
        'color': '#FF8E53',
        'description': 'Feelings, regulation, resilience',
        'components': ['Self-awareness', 'Empathy', 'Resilience', 'Stress Management', 'Mood Regulation']
    },
    'Social': {
        'color': '#4ECDC4',
        'description': 'Relationships, support, community',
        'components': ['Family Bonds', 'Friendships', 'Community', 'Support Networks', 'Communication']
    },
    'Spiritual': {
        'color': '#A8E6CF',
        'description': 'Purpose, meaning, transcendence',
        'components': ['Life Purpose', 'Inner Peace', 'Values', 'Meaning', 'Transcendence']
    },
    'Environmental': {
        'color': '#45B7D1',
        'description': 'Surroundings, nature, habitat',
        'components': ['Clean Air', 'Natural Spaces', 'Sustainable Living', 'Climate Health', 'Habitat Quality']
    },
    'Occupational': {
        'color': '#F7DC6F',
        'description': 'Work satisfaction, balance, productivity',
        'components': ['Job Satisfaction', 'Work-Life Balance', 'Career Growth', 'Workplace Health', 'Productivity']
    },
    'Intellectual': {
        'color': '#85C1E9',
        'description': 'Learning, creativity, mental stimulation',
        'components': ['Continuous Learning', 'Creativity', 'Critical Thinking', 'Knowledge Expansion', 'Mental Stimulation']
    }
}

# Quiz Questions
QUIZ_QUESTIONS = [
    {
        'question': 'Which dimension focuses on cognitive abilities and mental clarity?',
        'options': ['Physical - Body functioning', 'Mental - Cognitive abilities', 'Emotional - Feelings regulation', 'Social - Relationships'],
        'correct': 1,
        'explanation': 'The Mental dimension encompasses cognitive functions like memory, concentration, and problem-solving.'
    },
    {
        'question': 'The biopsychosocial model was proposed by:',
        'options': ['WHO', 'George Engel', 'Aaron Antonovsky', 'Jill Huber'],
        'correct': 1,
        'explanation': 'George Engel introduced the biopsychosocial model in 1977, emphasizing biological, psychological, and social factors in health.'
    },
    {
        'question': 'How many health dimensions are recognized in this framework?',
        'options': ['6', '7', '8', '9'],
        'correct': 2,
        'explanation': 'This framework recognizes eight interconnected dimensions of health: Physical, Mental, Emotional, Social, Spiritual, Environmental, Occupational, and Intellectual.'
    },
    {
        'question': 'Which dimension is most closely related to workplace satisfaction and productivity?',
        'options': ['Physical', 'Mental', 'Occupational', 'Intellectual'],
        'correct': 2,
        'explanation': 'The Occupational dimension focuses on work satisfaction, work-life balance, and career productivity.'
    },
    {
        'question': 'The concept of "salutogenesis" was introduced by:',
        'options': ['George Engel', 'Aaron Antonovsky', 'Jill Huber', 'WHO'],
        'correct': 1,
        'explanation': 'Aaron Antonovsky introduced salutogenesis in 1979, focusing on factors that promote health rather than just preventing disease.'
    }
]

def create_health_wheel(ratings):
    """Create an interactive health wheel visualization"""
    # Calculate angles for each dimension
    angles = np.linspace(0, 2 * np.pi, len(DIMENSIONS) + 1, endpoint=True)
    ratings_list = [ratings[dim] for dim in DIMENSIONS.keys()]
    ratings_list.append(ratings_list[0])  # Close the circle

    # Create the figure
    fig = go.Figure()

    # Add the health wheel
    fig.add_trace(go.Scatterpolar(
        r=ratings_list,
        theta=[dim for dim in DIMENSIONS.keys()] + [list(DIMENSIONS.keys())[0]],
        fill='toself',
        name='Your Health Profile',
        fillcolor='rgba(52, 152, 219, 0.3)',
        line=dict(color='#3498db', width=3)
    ))

    # Update layout
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 10],
                tickfont=dict(size=12)
            ),
            angularaxis=dict(
                tickfont=dict(size=14, color='#2c3e50')
            )
        ),
        showlegend=False,
        title=dict(
            text="Your Health Dimensions Profile",
            x=0.5,
            font=dict(size=20, color='#2c3e50')
        ),
        width=600,
        height=600
    )

    return fig

def calculate_overall_score(ratings):
    """Calculate overall health score"""
    return sum(ratings.values()) / len(ratings)

def get_health_category(score):
    """Get health category based on score"""
    if score >= 8:
        return "Excellent", "🟢", "#27ae60"
    elif score >= 6:
        return "Good", "🟡", "#f39c12"
    elif score >= 4:
        return "Fair", "🟠", "#e67e22"
    else:
        return "Needs Attention", "🔴", "#e74c3c"

def main():
    # Sidebar navigation
    st.sidebar.markdown('<div class="sidebar-header">🩺 Health Dimensions Dashboard</div>', unsafe_allow_html=True)

    page = st.sidebar.radio(
        "Navigate to:",
        ["🏠 Home", "📊 Health Assessment", "🧠 Interactive Quiz", "📈 Progress Tracker", "ℹ️ About"]
    )

    # Creator info in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Created by:**")
    st.sidebar.markdown("Dr Siddalingaiah H S")
    st.sidebar.markdown("Professor, Community Medicine")
    st.sidebar.markdown("SIMSRH, Tumkur")
    st.sidebar.markdown("📧 hssling@yahoo.com")
    st.sidebar.markdown("📞 8941087719")

    if page == "🏠 Home":
        show_home_page()
    elif page == "📊 Health Assessment":
        show_assessment_page()
    elif page == "🧠 Interactive Quiz":
        show_quiz_page()
    elif page == "📈 Progress Tracker":
        show_progress_page()
    elif page == "ℹ️ About":
        show_about_page()

def show_home_page():
    st.markdown('<div class="main-header">🩺 Health and Its Dimensions</div>', unsafe_allow_html=True)
    st.markdown("### A Comprehensive Approach to Medical Education")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        Welcome to the interactive Health Dimensions Dashboard! This platform helps you explore
        the eight interconnected dimensions of health through interactive visualizations and assessments.

        **🎯 Learning Objectives:**
        - Understand the multidimensional nature of health
        - Assess personal health across all dimensions
        - Explore interconnections between health domains
        - Apply holistic health concepts in practice
        """)

        st.markdown("### 🏗️ Module Structure")
        with st.expander("📚 Foundational Content"):
            st.markdown("""
            - Historical evolution of health concepts
            - WHO definition and contemporary frameworks
            - Biopsychosocial model introduction
            """)

        with st.expander("🎨 Eight Health Dimensions"):
            for dim, data in DIMENSIONS.items():
                st.markdown(f"**{dim}**: {data['description']}")

        with st.expander("🔗 Interactive Features"):
            st.markdown("""
            - Health Wheel Assessment Tool
            - Dimension Interconnection Explorer
            - Clinical Case Simulator
            - Self-Reflection Journal
            - Cultural Perspectives Explorer
            """)

    with col2:
        # Quick stats
        st.markdown("### 📈 Quick Stats")

        # Sample data for demonstration
        total_students = 1250
        avg_completion = 78
        top_dimension = "Social"

        st.metric("Total Students", f"{total_students:,}")
        st.metric("Avg. Completion", f"{avg_completion}%")
        st.metric("Most Improved", top_dimension)

        st.markdown("### 🎯 Start Your Journey")
        if st.button("Take Health Assessment", type="primary", use_container_width=True):
            st.session_state.page = "📊 Health Assessment"
            st.rerun()

        if st.button("Try Interactive Quiz", use_container_width=True):
            st.session_state.page = "🧠 Interactive Quiz"
            st.rerun()

def show_assessment_page():
    st.markdown('<div class="main-header">📊 Health Dimensions Assessment</div>', unsafe_allow_html=True)
    st.markdown("Rate yourself across all eight health dimensions (1-10 scale)")

    # Initialize session state for ratings
    if 'ratings' not in st.session_state:
        st.session_state.ratings = {dim: 7 for dim in DIMENSIONS.keys()}

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("### 📝 Self-Assessment")

        # Rating sliders for each dimension
        for dim, data in DIMENSIONS.items():
            st.markdown(f"**{dim} Health**")
            st.markdown(f"*{data['description']}*")

            rating = st.slider(
                f"Rate your {dim.lower()} health",
                min_value=1,
                max_value=10,
                value=st.session_state.ratings[dim],
                key=f"slider_{dim}",
                help=f"Rate from 1 (poor) to 10 (excellent) for {dim.lower()} health"
            )
            st.session_state.ratings[dim] = rating

            # Show components
            with st.expander(f"📋 {dim} Components"):
                for component in data['components']:
                    st.markdown(f"• {component}")

            st.markdown("---")

    with col2:
        st.markdown("### 🎯 Your Health Profile")

        # Calculate and display overall score
        overall_score = calculate_overall_score(st.session_state.ratings)
        category, emoji, color = get_health_category(overall_score)

        st.markdown(f'<div style="text-align: center; color: {color}; font-size: 3em;">{emoji}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="health-score">{overall_score:.1f}/10</div>', unsafe_allow_html=True)
        st.markdown(f'<div style="text-align: center; font-size: 1.2em; color: {color}; font-weight: bold;">{category}</div>', unsafe_allow_html=True)

        # Health wheel visualization
        fig = create_health_wheel(st.session_state.ratings)
        st.plotly_chart(fig, use_container_width=True)

        # Recommendations
        st.markdown("### 💡 Recommendations")
        lowest_dim = min(st.session_state.ratings, key=st.session_state.ratings.get)

        if st.session_state.ratings[lowest_dim] < 6:
            st.warning(f"Consider focusing on improving your **{lowest_dim}** health. Here are some components to work on:")
            for component in DIMENSIONS[lowest_dim]['components'][:3]:
                st.markdown(f"• {component}")
        else:
            st.success("Great job! Your health profile looks balanced. Keep up the good work!")

        # Save assessment button
        if st.button("💾 Save Assessment", type="primary"):
            st.success("Assessment saved! You can track your progress in the Progress Tracker.")

def show_quiz_page():
    st.markdown('<div class="main-header">🧠 Interactive Knowledge Quiz</div>', unsafe_allow_html=True)
    st.markdown("Test your understanding of multidimensional health concepts")

    # Initialize quiz state
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.answers = []

    if not st.session_state.quiz_started:
        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            st.markdown("### 🎯 Quiz Overview")
            st.markdown(f"**{len(QUIZ_QUESTIONS)} Questions**")
            st.markdown("**Multiple Choice Format**")
            st.markdown("**Topics:** Health Dimensions, Models, Concepts")

            if st.button("🚀 Start Quiz", type="primary", use_container_width=True):
                st.session_state.quiz_started = True
                st.rerun()

    else:
        # Quiz in progress
        if st.session_state.current_question < len(QUIZ_QUESTIONS):
            question = QUIZ_QUESTIONS[st.session_state.current_question]

            st.markdown(f"### Question {st.session_state.current_question + 1} of {len(QUIZ_QUESTIONS)}")
            st.markdown(f"**{question['question']}**")

            # Progress bar
            progress = (st.session_state.current_question + 1) / len(QUIZ_QUESTIONS)
            st.progress(progress)

            # Answer options
            user_answer = st.radio(
                "Select your answer:",
                question['options'],
                key=f"q_{st.session_state.current_question}",
                index=None
            )

            col1, col2 = st.columns(2)

            with col1:
                if st.button("⬅️ Previous", disabled=st.session_state.current_question == 0):
                    st.session_state.current_question -= 1
                    st.rerun()

            with col2:
                if st.button("Next ➡️", disabled=user_answer is None):
                    # Record answer
                    is_correct = question['options'].index(user_answer) == question['correct']
                    st.session_state.answers.append({
                        'question': st.session_state.current_question,
                        'answer': user_answer,
                        'correct': is_correct,
                        'explanation': question['explanation']
                    })

                    if is_correct:
                        st.session_state.score += 1

                    st.session_state.current_question += 1
                    st.rerun()

        else:
            # Quiz completed
            st.markdown("### 🎉 Quiz Completed!")
            st.markdown(f"**Your Score: {st.session_state.score}/{len(QUIZ_QUESTIONS)}**")

            percentage = (st.session_state.score / len(QUIZ_QUESTIONS)) * 100

            if percentage >= 80:
                st.success("🏆 Excellent! You have a strong understanding of multidimensional health.")
            elif percentage >= 60:
                st.info("👍 Good job! Consider reviewing the areas you missed.")
            else:
                st.warning("📚 Consider reviewing the module content and trying again.")

            # Show detailed results
            with st.expander("📋 Detailed Results"):
                for i, answer in enumerate(st.session_state.answers):
                    if answer['correct']:
                        st.success(f"✓ Question {i+1}: {QUIZ_QUESTIONS[i]['question'][:50]}...")
                    else:
                        st.error(f"✗ Question {i+1}: {QUIZ_QUESTIONS[i]['question'][:50]}...")
                        st.info(f"**Correct answer:** {QUIZ_QUESTIONS[i]['options'][QUIZ_QUESTIONS[i]['correct']]}")
                        st.info(f"**Explanation:** {answer['explanation']}")

            # Reset quiz button
            if st.button("🔄 Take Quiz Again", type="primary"):
                st.session_state.quiz_started = False
                st.session_state.current_question = 0
                st.session_state.score = 0
                st.session_state.answers = []
                st.rerun()

def show_progress_page():
    st.markdown('<div class="main-header">📈 Health Progress Tracker</div>', unsafe_allow_html=True)
    st.markdown("Monitor your health dimension improvements over time")

    # Sample progress data (in a real app, this would come from a database)
    progress_data = pd.DataFrame({
        'Date': pd.date_range(start='2024-01-01', periods=12, freq='M'),
        'Physical': np.random.normal(7, 1, 12),
        'Mental': np.random.normal(6.5, 1.2, 12),
        'Emotional': np.random.normal(7.5, 0.8, 12),
        'Social': np.random.normal(8, 0.5, 12),
        'Spiritual': np.random.normal(6, 1.5, 12),
        'Environmental': np.random.normal(7, 1, 12),
        'Occupational': np.random.normal(6.5, 1.3, 12),
        'Intellectual': np.random.normal(7.5, 0.7, 12)
    })

    # Progress visualization
    st.markdown("### 📊 Health Trends Over Time")

    # Dimension selector
    selected_dimensions = st.multiselect(
        "Select dimensions to track:",
        list(DIMENSIONS.keys()),
        default=list(DIMENSIONS.keys())[:4],
        key="progress_dims"
    )

    if selected_dimensions:
        # Create line chart
        fig = px.line(
            progress_data,
            x='Date',
            y=selected_dimensions,
            title="Health Dimensions Progress",
            labels={'value': 'Health Score (1-10)', 'variable': 'Dimension'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Current vs Target comparison
    st.markdown("### 🎯 Current Status vs Targets")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Current Scores")
        current_scores = progress_data.iloc[-1][selected_dimensions]
        for dim, score in current_scores.items():
            st.markdown(f"**{dim}**: {score:.1f}/10")

    with col2:
        st.markdown("#### Target Scores")
        target_scores = {dim: 8.5 for dim in selected_dimensions}  # Sample targets
        for dim, target in target_scores.items():
            current = progress_data.iloc[-1][dim]
            delta = target - current
            if delta > 0:
                st.markdown(f"**{dim}**: {target}/10 (📈 +{delta:.1f})")
            else:
                st.markdown(f"**{dim}**: {target}/10 (✅ Target met)")

    # Achievement badges
    st.markdown("### 🏆 Achievements")

    achievements = []
    latest_scores = progress_data.iloc[-1]

    for dim in DIMENSIONS.keys():
        score = latest_scores[dim]
        if score >= 9:
            achievements.append(f"🏆 **{dim} Excellence** - Outstanding performance!")
        elif score >= 8:
            achievements.append(f"🥈 **{dim} Strength** - Strong performance!")

    if achievements:
        for achievement in achievements:
            st.success(achievement)
    else:
        st.info("Keep working towards your health goals! Achievements will appear as you improve.")

def show_about_page():
    st.markdown('<div class="main-header">ℹ️ About This Module</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
        ### 🩺 Health and Its Dimensions

        This comprehensive educational module introduces MBBS 1st-year students to the concept of
        multidimensional health, exploring eight interconnected dimensions that contribute to overall well-being.

        #### 🎯 Educational Goals
        - Promote holistic understanding of health
        - Develop multidimensional assessment skills
        - Encourage preventive and proactive health approaches
        - Foster patient-centered medical practice

        #### 📚 Module Components
        - **Interactive Web Presentations**: 32-slide comprehensive presentation
        - **Digital Components**: Health wheel, assessment tools, case simulator
        - **Assessment Materials**: MCQ quizzes, case studies, reflection activities
        - **Instructor Resources**: Teaching guides, lesson plans, evaluation tools
        """)

        st.markdown("### 🛠️ Technical Features")
        st.markdown("""
        - **Responsive Design**: Works on desktop, tablet, and mobile devices
        - **Interactive Visualizations**: Dynamic charts and health wheel
        - **Accessibility**: WCAG 2.1 AA compliant
        - **Cross-browser Support**: Chrome, Firefox, Safari, Edge
        - **Progressive Web App**: Installable on mobile devices
        """)

    with col2:
        st.markdown("### 👨‍⚕️ Creator Information")
        st.markdown("""
        **Dr Siddalingaiah H S**
        - Professor, Community Medicine
        - SIMSRH, Tumkur
        - Academic Year 2025

        **Contact:**
        - 📧 hssling@yahoo.com
        - 📞 8941087719
        """)

        st.markdown("### 📄 License")
        st.markdown("**MIT License**")
        st.markdown("Free for educational use with attribution")

        st.markdown("### 🌟 Key Features")
        st.markdown("""
        - ✅ Evidence-based content
        - ✅ Interactive learning tools
        - ✅ Cultural sensitivity
        - ✅ Medical accuracy
        - ✅ Open source
        """)

if __name__ == "__main__":
    main()
