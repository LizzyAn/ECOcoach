import streamlit as st
from src.agents import (
    RootAgent, ProfileAgent, EnergyAgent, TransportAgent,
    MealPlannerAgent, ShoppingAgent, WasteAgent, EvalAgent
)
from src.database.db_manager import DatabaseManager
from src.utils.metrics import MetricsCalculator
from config.settings import settings

# Page config
st.set_page_config(
    page_title="🌱 EcoCoach - AI Sustainability Assistant",
    page_icon="🌱",
    layout="wide"
)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = None
if 'actions' not in st.session_state:
    st.session_state.actions = []

# Initialize agents
@st.cache_resource
def init_agents():
    return {
        "root": RootAgent(),
        "profile": ProfileAgent(),
        "energy": EnergyAgent(),
        "transport": TransportAgent(),
        "meal": MealPlannerAgent(),
        "shopping": ShoppingAgent(),
        "waste": WasteAgent(),
        "eval": EvalAgent()
    }

agents = init_agents()
db = DatabaseManager()

# Sidebar
with st.sidebar:
    st.title("🌱 EcoCoach")
    st.markdown("---")
    
    # API Key check
    if not settings.GOOGLE_API_KEY:
        st.error("⚠️ Please add your Google API key to .env file")
        st.info("Get your key at: https://makersuite.google.com/app/apikey")
    else:
        st.success("✅ API Key Configured")
    
    st.markdown("---")
    
    # User profile section
    with st.expander("👤 Profile Setup"):
        username = st.text_input("Username", value="demo_user")
        location = st.text_input("Location", value="San Francisco, CA")
        household = st.number_input("Household Size", min_value=1, max_value=10, value=2)
        diet = st.selectbox("Diet", ["Omnivore", "Vegetarian", "Vegan", "Flexitarian"])
        commute = st.selectbox("Commute Type", ["Car", "Bus", "Train", "Bike", "Walk"])
        distance = st.number_input("Commute Distance (miles)", min_value=0, max_value=100, value=10)
        
        if st.button("Save Profile"):
            profile = {
                "location": location,
                "household_size": household,
                "diet": diet.lower(),
                "commute_type": commute.lower(),
                "commute_distance": distance
            }
            st.session_state.user_profile = profile
            st.success("Profile saved!")
    
    st.markdown("---")
    
    # Metrics display
    if st.session_state.actions:
        st.subheader("📊 Your Impact")
        metrics = MetricsCalculator.calculate_total_impact(st.session_state.actions)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("CO₂e Saved", f"{metrics['total_co2e_saved_kg']} kg")
            st.metric("Trees Equivalent", metrics['equivalent_trees'])
        with col2:
            st.metric("Energy Saved", f"{metrics['total_kwh_saved']} kWh")
            acceptance = MetricsCalculator.calculate_acceptance_rate(st.session_state.actions)
            st.metric("Acceptance Rate", f"{acceptance}%")

# Main content
st.title("🌱 EcoCoach - Your AI Sustainability Assistant")

# Tab navigation
tab1, tab2, tab3 = st.tabs(["💬 Chat", "📈 Dashboard", "ℹ️ About"])

with tab1:
    st.markdown("Ask me anything about energy, transport, meals, shopping, or waste!")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "data" in message and message["data"]:
                with st.expander("📊 See Details"):
                    st.json(message["data"])
    
    # Chat input
    if prompt := st.chat_input("How can I reduce my carbon footprint?"):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Route to appropriate agent
                root_response = agents["root"].route_query(prompt)
                
                # Get response from specific agent
                if root_response == "energy":
                    result = agents["energy"].process(prompt, st.session_state.user_profile)
                elif root_response == "transport":
                    result = agents["transport"].process(prompt, st.session_state.user_profile)
                elif root_response == "meal":
                    result = agents["meal"].process(prompt, st.session_state.user_profile)
                elif root_response == "shopping":
                    result = agents["shopping"].process(prompt, st.session_state.user_profile)
                elif root_response == "waste":
                    result = agents["waste"].process(prompt, st.session_state.user_profile)
                elif root_response == "profile":
                    result = agents["profile"].process(prompt, st.session_state.user_profile)
                else:
                    result = agents["root"].process(prompt, st.session_state.user_profile)
                
                response_text = result.get("response", "I'm here to help with your sustainability journey!")
                st.markdown(response_text)
                
                # Show additional data
                data = {k: v for k, v in result.items() if k not in ["response", "success", "agent"]}
                if data:
                    with st.expander("📊 See Details"):
                        st.json(data)
                
                # Save message
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "data": data
                })
                
                # Track action
                st.session_state.actions.append({
                    "agent": result.get("agent"),
                    "accepted": True,
                    "impact_co2e": 1.5,  # Placeholder
                    "impact_kwh": 5.0   # Placeholder
                })

with tab2:
    st.header("📈 Impact Dashboard")
    
    if not st.session_state.actions:
        st.info("Start chatting to see your impact metrics!")
    else:
        # Display metrics
        metrics = MetricsCalculator.calculate_total_impact(st.session_state.actions)
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                label="CO₂e Saved",
                value=f"{metrics['total_co2e_saved_kg']} kg",
                delta="12.5 kg this week"
            )
        
        with col2:
            st.metric(
                label="Energy Saved",
                value=f"{metrics['total_kwh_saved']} kWh",
                delta="8 kWh this week"
            )
        
        with col3:
            acceptance = MetricsCalculator.calculate_acceptance_rate(st.session_state.actions)
            st.metric(
                label="Acceptance Rate",
                value=f"{acceptance}%",
                delta="5% improvement"
            )
        
        with col4:
            st.metric(
                label="Active Days",
                value="23 days",
                delta="2 days"
            )
        
        st.markdown("---")
        
        # Equivalents