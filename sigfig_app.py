import streamlit as st
import re
import math

def count_significant_figures(number):
    """Count the number of significant figures in a number string"""
    if not number:
        return 0

    number = number.replace(" ", "")
    
    if number.startswith('+') or number.startswith('-'):
        number = number[1:]
    
    if 'e' in number.lower():
        parts = number.lower().split('e')
        coefficient = parts[0]
        return count_significant_figures(coefficient)
    
    has_decimal = '.' in number
    without_decimal = number.replace('.', '')
    
    first_non_zero = -1
    for i in range(len(without_decimal)):
        if without_decimal[i] != '0':
            first_non_zero = i
            break
    
    if first_non_zero == -1:
        return 0
    
    last_non_zero = len(without_decimal) - 1
    if not has_decimal:
        for i in range(len(without_decimal) - 1, first_non_zero - 1, -1):
            if without_decimal[i] != '0':
                last_non_zero = i
                break
    
    count = 0
    for i in range(first_non_zero, last_non_zero + 1):
        if without_decimal[i].isdigit():
            count += 1
    
    return count

def round_to_significant_figures(number, significant_figures):
    if significant_figures <= 0:
        return "0"
    
    try:
        value = float(number)
        
        if value == 0:
            return "0"
        
        magnitude = math.pow(10, significant_figures - 1 - math.floor(math.log10(abs(value))))
        rounded = round(value * magnitude) / magnitude
        
        if abs(rounded) < 0.001 or abs(rounded) >= 1e9:
            format_str = f".{significant_figures}g"
            return format(rounded, format_str)
        else:
            decimal_places = significant_figures - math.floor(math.log10(abs(rounded))) - 1
            decimal_places = max(0, decimal_places)
            
            if decimal_places > 0:
                return f"{rounded:.{decimal_places}f}"
            else:
                return str(int(rounded))
                
    except (ValueError, TypeError):
        return "Invalid number"

def main():
    st.set_page_config(
        page_title="Physics Significant Figures Analyzer",
        page_icon="🔬",
        layout="centered"
    )
    
    # Fixed CSS with proper container sizing
    st.markdown("""
    <style>
    .stApp {
        background-color: #0d1b2a;
    }
    .main-container {
        background-color: #1b263b;
        padding: 25px;
        border-radius: 15px;
        border: 1px solid #415a77;
        max-width: 600px;
        margin: 20px auto;
    }
    .title-text {
        color: #64ffda;
        font-size: 26px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
        line-height: 1.3;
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
        margin-bottom: 15px;
    }
    .stTextInput input {
        background-color: #1b263b !important;
        border: 2px solid #415a77 !important;
        border-radius: 8px !important;
        color: #e6f1ff !important;
        font-size: 16px;
        padding: 12px !important;
        width: 100% !important;
    }
    .stButton button {
        background-color: #64ffda !important;
        color: #0d1b2a !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: bold !important;
        font-size: 16px !important;
        width: 100% !important;
        margin: 10px 0 !important;
    }
    .result-box {
        background-color: #1b263b;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #64ffda;
        margin: 15px 0;
        max-width: 100%;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    .result-header {
        color: #64ffda;
        font-size: 18px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 12px;
    }
    .result-content {
        color: #e6f1ff;
        font-size: 16px;
        text-align: center;
        line-height: 1.5;
        max-width: 100%;
        word-wrap: break-word;
    }
    .rules-box {
        background-color: #1b263b;
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #4cc9f0;
        margin: 15px 0;
        max-width: 100%;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    .rules-header {
        color: #4cc9f0;
        font-size: 18px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 12px;
    }
    .rules-content {
        color: #ccd6f6;
        font-size: 14px;
        line-height: 1.6;
        max-width: 100%;
        word-wrap: break-word;
    }
    .rule-item {
        margin-bottom: 8px;
        padding: 5px 0;
    }
    .success-text {
        color: #64ffda;
        font-weight: 600;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Main container
    st.markdown('<div class="main-container">', unsafe_allow_html=True)
    
    # Header
    st.markdown('<div class="title-text">🔬 Physics Significant Figures Analyzer</div>', unsafe_allow_html=True)
    
    # Input Section
    st.markdown('<div class="subheader">Enter your measured value below:</div>', unsafe_allow_html=True)
    
    input_number = st.text_input(
        "Enter number",
        placeholder="eg. 0.004560 or 3.20e-4",
        label_visibility="collapsed"
    )
    
    st.markdown('<div class="example-text">Examples: 0.004560, 3.20e-4, 123.450, -0.00789</div>', unsafe_allow_html=True)
    
    # Calculate Button
    if st.button("**Calculate Significant Figures**", use_container_width=True):
        input_number = input_number.strip()
        
        if not input_number:
            st.error("⚠️ Please enter a number")
        else:
            try:
                input_number_clean = input_number.replace(" ", "")
                sig_figs = count_significant_figures(input_number_clean)
                rounded_number = round_to_significant_figures(input_number_clean, sig_figs)
                
                # Display results in a contained box
                st.markdown("""
                <div class="result-box">
                    <div class="result-header">📊 Analysis Results</div>
                    <div class="result-content">
                        <div class="success-text">Significant Figures: """ + str(sig_figs) + """</div>
                        <div class="success-text">Rounded Value: """ + str(rounded_number) + """</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
            except Exception as e:
                st.error("❌ Error processing number")
    
    # Rules Section in a properly contained box
    st.markdown("""
    <div class="rules-box">
        <div class="rules-header">📚 Significant Figure Rules</div>
        <div class="rules-content">
            <div class="rule-item">✨ <strong>Non-zero digits</strong> are always significant</div>
            <div class="rule-item">🔢 <strong>Zeros between non-zero digits</strong> are significant</div>
            <div class="rule-item">🚫 <strong>Leading zeros</strong> are NOT significant</div>
            <div class="rule-item">✅ <strong>Trailing zeros</strong> are significant only if there is a decimal point</div>
            <div class="rule-item">🧪 <strong>In scientific notation</strong>, the exponent does not affect significant figures</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close main-container

if __name__ == "__main__":
    main()
