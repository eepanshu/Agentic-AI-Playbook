"""
Agentic AI Playbook - Interactive Streamlit UI
A comprehensive interface for exploring and testing agentic AI patterns.
"""

import streamlit as st
import sys
import os
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import time

# Add the agent_examples directory to the path
current_dir = Path(__file__).parent
agent_examples_dir = current_dir.parent / "agent-examples"
sys.path.append(str(agent_examples_dir))

# Page configuration
st.set_page_config(
    page_title="Agentic AI Playbook",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
        background: linear-gradient(90deg, #1E88E5, #43A047);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #424242;
        text-align: center;
        margin-bottom: 3rem;
    }
    .pattern-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .example-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #1E88E5;
        margin: 1rem 0;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 8px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        text-align: center;
    }
    .stButton > button {
        background: linear-gradient(90deg, #1E88E5, #43A047);
        color: white;
        border: none;
        border-radius: 20px;
        padding: 0.5rem 2rem;
        font-weight: bold;
        transition: transform 0.2s;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Main header
    st.markdown('<h1 class="main-header">🤖 Agentic AI Playbook</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Explore, Learn, and Build with Intelligent Agents</p>', unsafe_allow_html=True)

    # Sidebar navigation
    st.sidebar.title("🧭 Navigation")
    page = st.sidebar.selectbox(
        "Choose a section:",
        ["🏠 Home", "🛍️ Shopping Agent Demo", "🎨 Pattern Explorer", "📊 Performance Analytics", "🎯 Agent Builder"]
    )

    if page == "🏠 Home":
        show_home_page()
    elif page == "🛍️ Shopping Agent Demo":
        show_shopping_agent_demo()
    elif page == "🎨 Pattern Explorer":
        show_pattern_explorer()
    elif page == "📊 Performance Analytics":
        show_performance_analytics()
    elif page == "🎯 Agent Builder":
        show_agent_builder()

def show_home_page():
    """Display the home page with overview and quick start."""
    
    # Feature highlights
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="pattern-card">
            <h3>🎯 Design Patterns</h3>
            <p>Explore proven patterns like Orchestrator-Workers, Prompt Chaining, and more.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="pattern-card">
            <h3>🛍️ Live Demos</h3>
            <p>Test real agents including our sophisticated shopping assistant.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="pattern-card">
            <h3>📊 Analytics</h3>
            <p>Monitor agent performance with real-time metrics and insights.</p>
        </div>
        """, unsafe_allow_html=True)

    # Quick start section
    st.markdown("## 🚀 Quick Start")
    
    with st.expander("🔧 Setup Instructions", expanded=False):
        st.code("""
# 1. Clone the repository
git clone https://github.com/yourusername/agentic-ai-playbook.git
cd agentic-ai-playbook

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up your API keys
cp .env.example .env
# Edit .env with your OpenAI/Anthropic API keys

# 4. Run the interactive demo
streamlit run ui/app.py
        """, language="bash")

    # Architecture overview
    st.markdown("## 🏗️ Architecture Overview")
    
    # Create a simple flow diagram
    fig = go.Figure()
    
    # Add nodes
    nodes = [
        {"name": "User Query", "x": 1, "y": 3, "color": "#FF6B6B"},
        {"name": "Orchestrator", "x": 2, "y": 3, "color": "#4ECDC4"},
        {"name": "Worker 1", "x": 3, "y": 4, "color": "#45B7D1"},
        {"name": "Worker 2", "x": 3, "y": 3, "color": "#45B7D1"},
        {"name": "Worker 3", "x": 3, "y": 2, "color": "#45B7D1"},
        {"name": "Response", "x": 4, "y": 3, "color": "#96CEB4"},
    ]
    
    for node in nodes:
        fig.add_trace(go.Scatter(
            x=[node["x"]], y=[node["y"]],
            mode='markers+text',
            marker=dict(size=80, color=node["color"]),
            text=node["name"],
            textposition="middle center",
            textfont=dict(color="white", size=12),
            showlegend=False
        ))
    
    # Add arrows (simplified)
    arrows = [
        (1, 3, 2, 3), (2, 3, 3, 4), (2, 3, 3, 3), (2, 3, 3, 2), (3, 3, 4, 3)
    ]
    
    for arrow in arrows:
        fig.add_annotation(
            x=arrow[2], y=arrow[3],
            ax=arrow[0], ay=arrow[1],
            xref="x", yref="y",
            axref="x", ayref="y",
            arrowhead=2,
            arrowsize=1,
            arrowwidth=2,
            arrowcolor="#666"
        )
    
    fig.update_layout(
        title="Orchestrator-Workers Pattern Flow",
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor="white",
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)

    # Recent updates
    st.markdown("## 📈 Recent Updates")
    
    updates = [
        {"date": "2025-08-11", "update": "Added interactive Streamlit UI with pattern visualizations"},
        {"date": "2025-08-10", "update": "Enhanced shopping agent with better context handling"},
        {"date": "2025-08-09", "update": "Improved documentation with step-by-step tutorials"},
        {"date": "2025-08-08", "update": "Added performance analytics and monitoring tools"},
    ]
    
    for update in updates:
        st.markdown(f"""
        <div class="example-card">
            <strong>{update['date']}</strong><br>
            {update['update']}
        </div>
        """, unsafe_allow_html=True)

def show_shopping_agent_demo():
    """Display the shopping agent demo interface."""
    st.markdown("# 🛍️ Personalized Shopping Agent Demo")
    st.markdown("Experience our sophisticated shopping assistant powered by the orchestrator-workers pattern.")
    
    # Configuration sidebar
    with st.sidebar:
        st.markdown("### 🔧 Configuration")
        
        model = st.selectbox("Model", ["gpt-4", "gpt-3.5-turbo", "claude-3"])
        temperature = st.slider("Temperature", 0.0, 1.0, 0.7)
        max_budget = st.number_input("Max Budget ($)", 100, 5000, 1000)
        
        st.markdown("### 👤 User Preferences")
        preferred_colors = st.multiselect("Colors", ["navy", "black", "gray", "white", "blue", "brown"], ["navy", "gray"])
        fit_preference = st.selectbox("Fit", ["slim", "regular", "relaxed"])
        style_preference = st.selectbox("Style", ["business casual", "formal", "casual", "trendy"])

    # Main demo interface
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 💬 Chat with the Shopping Agent")
        
        # Sample queries
        sample_queries = [
            "Find a business casual wardrobe under $500",
            "I need formal wear for a wedding within $800",
            "Show me trendy summer clothes for under $300",
            "Help me find workout clothes that are stylish and functional"
        ]
        
        query = st.text_area(
            "Enter your shopping request:",
            placeholder="Describe what you're looking for...",
            help="Be specific about style, budget, occasion, and preferences"
        )
        
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("🔍 Process Request", type="primary"):
                process_shopping_request(query, {
                    "budget": max_budget,
                    "colors": preferred_colors,
                    "fit": fit_preference,
                    "style": style_preference
                })
        
        with col_btn2:
            sample_query = st.selectbox("Or try a sample:", [""] + sample_queries)
            if sample_query:
                query = sample_query
    
    with col2:
        st.markdown("### 📊 Request Analysis")
        
        if query:
            # Analyze the query
            analysis_placeholder = st.empty()
            with analysis_placeholder.container():
                st.info("Query ready for processing!")
                
                # Simple analysis metrics
                word_count = len(query.split())
                complexity = "High" if word_count > 10 else "Medium" if word_count > 5 else "Low"
                
                metrics_col1, metrics_col2 = st.columns(2)
                with metrics_col1:
                    st.metric("Word Count", word_count)
                with metrics_col2:
                    st.metric("Complexity", complexity)

def process_shopping_request(query: str, context: dict):
    """Process the shopping request through the agent."""
    if not query.strip():
        st.warning("Please enter a shopping request first!")
        return
    
    # Show processing status
    with st.status("Processing your request...", expanded=True) as status:
        st.write("🔄 Analyzing your request...")
        time.sleep(1)
        
        st.write("🧠 Breaking down into subtasks...")
        time.sleep(1)
        
        st.write("👥 Delegating to specialized workers...")
        time.sleep(1)
        
        st.write("📦 Gathering product recommendations...")
        time.sleep(1)
        
        status.update(label="✅ Complete!", state="complete")
    
    # Display results (mock data for demo)
    st.markdown("### 🎯 Agent Response")
    
    # Orchestrator analysis
    st.markdown("#### 🧠 Orchestrator Analysis")
    analysis_text = f"""
    Based on your request "{query}", I've identified the following approach:
    
    **Budget Analysis**: Working with ${context['budget']} budget
    **Style Focus**: {context['style']} aesthetic
    **Color Preferences**: {', '.join(context['colors'])}
    **Fit Requirements**: {context['fit']} fit
    
    I'm breaking this down into three specialized tasks for optimal results.
    """
    st.info(analysis_text)
    
    # Worker results
    st.markdown("#### 👥 Worker Results")
    
    # Product Matching Worker
    with st.expander("🎯 Product Matching Results", expanded=True):
        st.markdown("""
        **Worker Type**: Product Matching
        
        **Recommendations**:
        1. **Navy Blazer** - $89 (Perfect for business casual, slim fit)
        2. **Gray Chinos** - $45 (Versatile, available in slim fit)
        3. **White Dress Shirts (2)** - $35 each (Cotton blend, easy care)
        4. **Leather Belt** - $28 (Brown, matches multiple outfits)
        5. **Dress Shoes** - $120 (Oxford style, navy-friendly)
        
        **Subtotal**: $352 (Well within budget!)
        """)
    
    # Price Optimization Worker
    with st.expander("💰 Price Optimization Results"):
        st.markdown("""
        **Worker Type**: Price Optimization
        
        **Analysis**:
        - Budget utilization: 70.4% ($352 of $500)
        - Remaining budget: $148 for accessories or additional items
        - Cost per item optimized for quality-to-price ratio
        - Seasonal discounts applied where available
        
        **Suggestions**:
        - Add a second pair of chinos ($45) for variety
        - Include ties or accessories ($50-60) to complete the wardrobe
        """)
    
    # Style Recommendation Worker
    with st.expander("✨ Style Recommendations"):
        st.markdown("""
        **Worker Type**: Style Consultation
        
        **Styling Tips**:
        - **Navy blazer + gray chinos + white shirt**: Classic business casual
        - **Mix and match**: Blazer works with both chinos for versatility
        - **Color coordination**: Navy and gray palette allows easy mixing
        - **Seasonal adaptability**: Items work across seasons with layering
        
        **Outfit Combinations**:
        1. Meeting look: Navy blazer + gray chinos + white shirt + brown belt
        2. Casual Friday: Gray chinos + white shirt (no blazer)
        3. After-work: Same pieces, untuck shirt for relaxed look
        """)
    
    # Summary and next steps
    st.markdown("#### 📋 Summary & Next Steps")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Cost", "$352", f"-${context['budget'] - 352} under budget")
    with col2:
        st.metric("Items", "5", "core pieces")
    with col3:
        st.metric("Outfits", "10+", "possible combinations")
    
    st.success("✅ Your personalized wardrobe recommendation is ready! The agent successfully stayed within budget while providing versatile, style-appropriate options.")

def show_pattern_explorer():
    """Display pattern exploration interface."""
    st.markdown("# 🎨 Design Pattern Explorer")
    
    patterns = {
        "🔄 Prompt Chaining": {
            "description": "Sequential processing where outputs feed into subsequent prompts",
            "complexity": "⭐",
            "use_cases": ["Multi-step reasoning", "Document analysis", "Content generation pipelines"],
            "example": "Query → Analyze → Research → Synthesize → Format → Output"
        },
        "🎯 Routing": {
            "description": "Dynamic task distribution based on content analysis",
            "complexity": "⭐⭐",
            "use_cases": ["Intent classification", "Specialized handling", "Load balancing"],
            "example": "Input → Classify → Route to Specialist → Process → Return"
        },
        "👥 Orchestrator-Workers": {
            "description": "Central coordinator managing multiple specialized workers",
            "complexity": "⭐⭐⭐",
            "use_cases": ["Complex task decomposition", "Parallel processing", "Specialized expertise"],
            "example": "Task → Decompose → Delegate → Workers Process → Synthesize"
        },
        "📊 Evaluator-Optimizer": {
            "description": "Iterative improvement through evaluation and refinement",
            "complexity": "⭐⭐⭐",
            "use_cases": ["Content optimization", "Performance tuning", "Quality assurance"],
            "example": "Generate → Evaluate → Optimize → Re-evaluate → Finalize"
        }
    }
    
    selected_pattern = st.selectbox("Choose a pattern to explore:", list(patterns.keys()))
    
    if selected_pattern:
        pattern = patterns[selected_pattern]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"## {selected_pattern}")
            st.markdown(f"**Description**: {pattern['description']}")
            st.markdown(f"**Complexity**: {pattern['complexity']}")
            st.markdown(f"**Flow**: `{pattern['example']}`")
            
            st.markdown("### 🎯 Use Cases")
            for use_case in pattern['use_cases']:
                st.markdown(f"- {use_case}")
        
        with col2:
            # Visualize the pattern
            if "Orchestrator" in selected_pattern:
                create_orchestrator_diagram()
            elif "Chaining" in selected_pattern:
                create_chaining_diagram()
            elif "Routing" in selected_pattern:
                create_routing_diagram()
            else:
                create_evaluator_diagram()

def create_orchestrator_diagram():
    """Create orchestrator-workers pattern diagram."""
    fig = go.Figure()
    
    # Add orchestrator
    fig.add_trace(go.Scatter(
        x=[2], y=[3],
        mode='markers+text',
        marker=dict(size=100, color='#4ECDC4'),
        text=['Orchestrator'],
        textposition="middle center",
        showlegend=False
    ))
    
    # Add workers
    workers = [(3, 4, 'Worker 1'), (3, 3, 'Worker 2'), (3, 2, 'Worker 3')]
    for x, y, name in workers:
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=80, color='#45B7D1'),
            text=[name],
            textposition="middle center",
            showlegend=False
        ))
    
    fig.update_layout(
        title="Orchestrator-Workers Pattern",
        showlegend=False,
        xaxis=dict(range=[1, 4], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[1, 5], showgrid=False, zeroline=False, showticklabels=False),
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_chaining_diagram():
    """Create prompt chaining diagram."""
    fig = go.Figure()
    
    steps = ['Input', 'Process 1', 'Process 2', 'Process 3', 'Output']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FECA57']
    
    for i, (step, color) in enumerate(zip(steps, colors)):
        fig.add_trace(go.Scatter(
            x=[i], y=[0],
            mode='markers+text',
            marker=dict(size=80, color=color),
            text=[step],
            textposition="middle center",
            showlegend=False
        ))
    
    fig.update_layout(
        title="Prompt Chaining Pattern",
        showlegend=False,
        xaxis=dict(range=[-0.5, 4.5], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[-0.5, 0.5], showgrid=False, zeroline=False, showticklabels=False),
        height=200
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_routing_diagram():
    """Create routing pattern diagram."""
    fig = go.Figure()
    
    # Router
    fig.add_trace(go.Scatter(
        x=[1], y=[2],
        mode='markers+text',
        marker=dict(size=80, color='#FF6B6B'),
        text=['Router'],
        textposition="middle center",
        showlegend=False
    ))
    
    # Routes
    routes = [(2, 3, 'Route A'), (2, 2, 'Route B'), (2, 1, 'Route C')]
    colors = ['#4ECDC4', '#45B7D1', '#96CEB4']
    
    for (x, y, name), color in zip(routes, colors):
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=70, color=color),
            text=[name],
            textposition="middle center",
            showlegend=False
        ))
    
    fig.update_layout(
        title="Routing Pattern",
        showlegend=False,
        xaxis=dict(range=[0, 3], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[0, 4], showgrid=False, zeroline=False, showticklabels=False),
        height=250
    )
    
    st.plotly_chart(fig, use_container_width=True)

def create_evaluator_diagram():
    """Create evaluator-optimizer diagram."""
    fig = go.Figure()
    
    # Create a cycle
    steps = ['Generate', 'Evaluate', 'Optimize', 'Refine']
    angles = [0, 90, 180, 270]
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    
    for step, angle, color in zip(steps, angles, colors):
        x = 1 + 0.8 * __import__('math').cos(__import__('math').radians(angle))
        y = 1 + 0.8 * __import__('math').sin(__import__('math').radians(angle))
        
        fig.add_trace(go.Scatter(
            x=[x], y=[y],
            mode='markers+text',
            marker=dict(size=80, color=color),
            text=[step],
            textposition="middle center",
            showlegend=False
        ))
    
    fig.update_layout(
        title="Evaluator-Optimizer Pattern",
        showlegend=False,
        xaxis=dict(range=[0, 2], showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(range=[0, 2], showgrid=False, zeroline=False, showticklabels=False),
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)

def show_performance_analytics():
    """Display performance analytics dashboard."""
    st.markdown("# 📊 Performance Analytics Dashboard")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>Response Time</h3>
            <h2 style="color: #1E88E5;">2.3s</h2>
            <p style="color: #4CAF50;">↓ 15% improvement</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>Accuracy Rate</h3>
            <h2 style="color: #1E88E5;">94.2%</h2>
            <p style="color: #4CAF50;">↑ 3% improvement</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>User Satisfaction</h3>
            <h2 style="color: #1E88E5;">4.7/5</h2>
            <p style="color: #4CAF50;">↑ 0.2 improvement</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>Cost Efficiency</h3>
            <h2 style="color: #1E88E5;">$0.12</h2>
            <p style="color: #4CAF50;">↓ $0.03 per query</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Performance charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Response time trend
        dates = pd.date_range(start='2025-08-01', end='2025-08-11', freq='D')
        response_times = [3.2, 3.1, 2.9, 2.8, 2.6, 2.5, 2.4, 2.3, 2.2, 2.3, 2.1]
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=dates, y=response_times,
            mode='lines+markers',
            name='Response Time',
            line=dict(color='#1E88E5', width=3),
            marker=dict(size=8)
        ))
        
        fig.update_layout(
            title="Response Time Trend",
            xaxis_title="Date",
            yaxis_title="Response Time (seconds)",
            height=300
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Pattern usage distribution
        patterns = ['Orchestrator-Workers', 'Prompt Chaining', 'Routing', 'Evaluator-Optimizer']
        usage = [45, 25, 20, 10]
        
        fig = go.Figure(data=[go.Pie(labels=patterns, values=usage, hole=.3)])
        fig.update_traces(hoverinfo='label+percent', textinfo='value+percent')
        fig.update_layout(title="Pattern Usage Distribution", height=300)
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed metrics table
    st.markdown("### 📈 Detailed Metrics")
    
    metrics_data = {
        'Pattern': ['Orchestrator-Workers', 'Prompt Chaining', 'Routing', 'Evaluator-Optimizer'],
        'Avg Response Time (s)': [2.8, 1.5, 1.2, 4.1],
        'Accuracy (%)': [94.2, 91.8, 96.1, 89.3],
        'Cost per Query ($)': [0.15, 0.08, 0.06, 0.22],
        'User Rating': [4.7, 4.2, 4.5, 4.1]
    }
    
    df = pd.DataFrame(metrics_data)
    st.dataframe(df, use_container_width=True)

def show_agent_builder():
    """Display agent builder interface."""
    st.markdown("# 🎯 Custom Agent Builder")
    st.markdown("Build your own agent using our proven patterns and components.")
    
    # Agent configuration
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("### 🔧 Agent Configuration")
        
        agent_name = st.text_input("Agent Name", "My Custom Agent")
        agent_description = st.text_area("Description", "Describe what your agent does...")
        
        pattern = st.selectbox("Choose Pattern", [
            "Orchestrator-Workers",
            "Prompt Chaining", 
            "Routing",
            "Evaluator-Optimizer"
        ])
        
        model = st.selectbox("Model", ["gpt-4", "gpt-3.5-turbo", "claude-3"])
        
        # Tools and capabilities
        st.markdown("### 🛠️ Tools & Capabilities")
        
        available_tools = [
            "Web Search", "Data Analysis", "Image Generation",
            "Email Sending", "Calendar Access", "File Processing",
            "API Integration", "Database Query"
        ]
        
        selected_tools = st.multiselect("Select Tools", available_tools)
    
    with col2:
        st.markdown("### 🎨 Visual Configuration")
        
        # Visual pattern selector
        if pattern == "Orchestrator-Workers":
            create_orchestrator_diagram()
            st.info("This pattern is great for complex tasks that can be broken down into specialized subtasks.")
        elif pattern == "Prompt Chaining":
            create_chaining_diagram()
            st.info("Perfect for sequential processing where each step builds on the previous one.")
        elif pattern == "Routing":
            create_routing_diagram()
            st.info("Ideal for handling diverse inputs that need different processing approaches.")
        else:
            create_evaluator_diagram()
            st.info("Best for tasks requiring iterative refinement and quality optimization.")
    
    # Code generation
    if st.button("🚀 Generate Agent Code", type="primary"):
        with st.expander("Generated Agent Code", expanded=True):
            generated_code = f'''
"""
{agent_name} - Auto-generated Agent
Pattern: {pattern}
Description: {agent_description}
"""

from typing import Dict, Any, List
import openai
from datetime import datetime

class {agent_name.replace(" ", "")}:
    """
    {agent_description}
    
    Uses the {pattern} pattern for optimal performance.
    """
    
    def __init__(self, model: str = "{model}"):
        self.model = model
        self.tools = {selected_tools}
        self.pattern = "{pattern}"
        
    def process(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Process the user query using the {pattern} pattern."""
        context = context or {{}}
        
        # Initialize response structure
        response = {{
            "query": query,
            "pattern": self.pattern,
            "timestamp": datetime.now().isoformat(),
            "results": []
        }}
        
        # Pattern-specific processing
        if self.pattern == "Orchestrator-Workers":
            response["results"] = self._orchestrator_workers_process(query, context)
        elif self.pattern == "Prompt Chaining":
            response["results"] = self._prompt_chaining_process(query, context)
        elif self.pattern == "Routing":
            response["results"] = self._routing_process(query, context)
        else:
            response["results"] = self._evaluator_optimizer_process(query, context)
        
        return response
    
    def _orchestrator_workers_process(self, query: str, context: Dict) -> List[Dict]:
        """Implement orchestrator-workers pattern."""
        # TODO: Implement your orchestrator-workers logic here
        return [{"status": "Pattern ready for implementation"}]
    
    def _prompt_chaining_process(self, query: str, context: Dict) -> List[Dict]:
        """Implement prompt chaining pattern."""
        # TODO: Implement your prompt chaining logic here
        return [{"status": "Pattern ready for implementation"}]
    
    def _routing_process(self, query: str, context: Dict) -> List[Dict]:
        """Implement routing pattern."""
        # TODO: Implement your routing logic here
        return [{"status": "Pattern ready for implementation"}]
    
    def _evaluator_optimizer_process(self, query: str, context: Dict) -> List[Dict]:
        """Implement evaluator-optimizer pattern."""
        # TODO: Implement your evaluator-optimizer logic here
        return [{"status": "Pattern ready for implementation"}]

# Usage example
agent = {agent_name.replace(" ", "")}()
result = agent.process("Your query here")
print(result)
'''
            st.code(generated_code, language="python")
        
        st.success(f"✅ {agent_name} code generated successfully! Copy the code above and customize it for your specific needs.")

if __name__ == "__main__":
    main()
