import streamlit as st
import re
import math

def count_significant_figures(number):
    """Count the number of significant figures in a number string"""
    if not number:
        return 0

    # Remove whitespace
    number = number.replace(" ", "")
    
    # Remove + or - sign at the beginning
    if number.startswith('+') or number.startswith('-'):
        number = number[1:]
    
    # Handle scientific notation
    if 'e' in number.lower():
        parts = number.lower().split('e')
        coefficient = parts[0]
        return count_significant_figures(coefficient)
    
    # Remove decimal point for counting, but track its position
    has_decimal = '.' in number
    without_decimal = number.replace('.', '')
    
    # Remove leading zeros
    first_non_zero = -1
    for i in range(len(without_decimal)):
        if without_decimal[i] != '0':
            first_non_zero = i
            break
    
    # If all zeros, return 0 significant figures
    if first_non_zero == -1:
        return 0
    
    # Remove trailing zeros if no decimal point
    last_non_zero = len(without_decimal) - 1
    if not has_decimal:
        for i in range(len(without_decimal) - 1, first_non_zero - 1, -1):
            if without_decimal[i] != '0':
                last_non_zero = i
                break
    
    # Count significant figures
    count = 0
    for i in range(first_non_zero, last_non_zero + 1):
        if without_decimal[i].isdigit():
            count += 1
    
    return count

def round_to_significant_figures(number, significant_figures):
    """Round a number to the specified number of significant figures"""
    if significant_figures <= 0:
        return "0"
    
    try:
        value = float(number)
        
        if value == 0:
            return "0"
        
        # Calculate the magnitude
        magnitude = math.pow(10, significant_figures - 1 - math.floor(math.log10(abs(value))))
        
        # Round and scale
        rounded = round(value * magnitude) / magnitude
        
        # Format the output to avoid scientific notation for small numbers
        if abs(rounded) < 0.001 or abs(rounded) >= 1e9:
            # Use formatting to show significant figures
            format_str = f".{significant_figures}g"
            return format(rounded, format_str)
        else:
            # Count decimal places needed
            decimal_places = significant_figures - math.floor(math.log10(abs(rounded))) - 1
            decimal_places = max(0, decimal_places)
            
            # Format with appropriate decimal places
            if decimal_places > 0:
                return f"{rounded:.{decimal_places}f}"
            else:
                return str(int(rounded))
                
    except (ValueError, TypeError):
        return "Invalid number"

def main():
    # Configure the page
    st.set_page_config(
        page_title="Physics Significant Figures Analyzer",
        page_icon="🔬",
        layout="centered"
    )
    
    # Custom CSS with enhanced dark theme - FIXED SYNTAX
    st.markdown("""
    <style>
    .main {
        background: #0d1b2a;
    }
    .stApp {
        background: #0d1b2a;
    }
    .app-container {
        background: rgba(13, 27, 42, 0.95);
        padding: 30px;
        border-radius: 15px;
        border: 1px solid #1e6091;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    .header {
        color: #e6f1ff;
        font-size: 28px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 25px;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.5);
    }
    .gradient-text {
        background: linear-gradient(90deg, #64ffda, #4cc9f0);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .subheader {
        color: #ccd6f6;
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    .example-text {
        color: #8892b0;
        font-size: 12px;
        font-style: italic;
        margin-top: 4px;
    }
    .stTextInput input {
        background-color: #1b263b !important;
        border: 2px solid #415a77 !important;
        border-radius: 8px !important;
        color: #e6f1ff !important;
        font-size: 16px;
        padding: 12px !important;
    }
    .stTextInput input:focus {
        border-color: #64ffda !important;
        box-shadow: 0 0 0 1px #64ffda !important;
    }
    .stButton button {
        background: linear-gradient(135deg, #64ffda, #4cc9f0) !important;
        color: #0d1b2a !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        transition: all 0.3s ease !important;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(100, 255, 218, 0.4) !important;
    }
    .result-box {
        background: rgba(27, 38, 59, 0.8);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #64ffda;
        margin: 20px 0;
        box-shadow: 0 4px 16px rgba(100, 255, 218, 0.1);
    }
    .result-header {
        color: #64ffda;
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 12px;
        text-align: center;
    }
    .result-content {
        color: #e6f1ff;
        font-size: 16px;
        text-align: center;
        line-height: 1.6;
    }
    .rules-box {
        background: rgba(27, 38, 59, 0.8);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #4cc9f0;
        margin: 20px 0;
        box-shadow: 0 4px 16px rgba(76, 201, 240, 0.1);
    }
    .rules-header {
        color: #4cc9f0;
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 12px;
        text-align: center;
    }
    .rules-content {
        color: #ccd6f6;
        font-size: 14px;
        line-height: 1.8;
    }
    .error-message {
        color: #ff6b6b !important;
        text-align: center;
        font-weight: 600;
    }
    .success-text {
        color: #64ffda !important;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main container
    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    
    # Header
    st.markdown('<div class="header"><span class="gradient-text">🔬 Physics Significant Figures Analyzer</span></div>', unsafe_allow_html=True)
    
    # Input Section
    st.markdown('<div class="subheader">Enter your measured value below:</div>', unsafe_allow_html=True)
    
    input_number = st.text_input(
        "Enter number",
        placeholder="eg. 0.004560 or 3.20e-4",
        label_visibility="collapsed"
    )
    
    st.markdown('<div class="example-text">Examples: 0.004560, 3.20e-4, 123.450, -0.00789</div>', unsafe_allow_html=True)
    
    # Calculate Button
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("**Calculate Significant Figures**", use_container_width=True):
            input_number = input_number.strip()
            
            if not input_number:
                st.error("⚠️ Please enter a number")
            else:
                try:
                    # Remove any whitespace
                    input_number_clean = input_number.replace(" ", "")
                    
                    # Calculate significant figures
                    sig_figs = count_significant_figures(input_number_clean)
                    rounded_number = round_to_significant_figures(input_number_clean, sig_figs)
                    
                    # Display results
                    st.markdown('<div class="result-box">', unsafe_allow_html=True)
                    st.markdown('<div class="result-header">📊 Analysis Results</div>', unsafe_allow_html=True)
                    st.markdown('<div class="result-content">', unsafe_allow_html=True)
                    st.markdown(f'<div class="success-text">Significant Figures: {sig_figs}</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="success-text">Rounded Value: {rounded_number}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                except Exception as e:
                    st.error("❌ Error processing number")
    
    # Rules Section
    st.markdown('<div class="rules-box">', unsafe_allow_html=True)
    st.markdown('<div class="rules-header">📚 Significant Figure Rules</div>', unsafe_allow_html=True)
    
    rules = """
    ✨ **Non-zero digits** are always significant  
    🔢 **Zeros between non-zero digits** are significant  
    🚫 **Leading zeros** are NOT significant  
    ✅ **Trailing zeros** are significant only if there is a decimal point  
    🧪 **In scientific notation**, the exponent does not affect significant figures  
    """
    
    st.markdown(f'<div class="rules-content">{rules}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close app-container

if __name__ == "__main__":
    main()
