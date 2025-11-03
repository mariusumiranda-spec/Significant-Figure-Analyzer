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
    
    # Custom CSS to match the original JavaFX styling
    st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stApp {
        background-color: #f5f5f5;
    }
    .result-box {
        background-color: #ecf0f1;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .rules-box {
        background-color: #e8f4f8;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .header {
        color: #2c3e50;
        font-size: 24px;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
    }
    .subheader {
        color: #34495e;
        font-size: 14px;
    }
    .example-text {
        color: #7f8c8d;
        font-size: 11px;
        font-style: italic;
    }
    .rules-header {
        color: #2980b9;
        font-size: 16px;
        font-weight: bold;
    }
    .result-header {
        color: #2c3e50;
        font-size: 16px;
        font-weight: bold;
    }
    .success-text {
        color: #64ffda;
    }
    .error-text {
        color: #ff6b6b;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<div class="header">Physics Significant Figures Analyzer</div>', unsafe_allow_html=True)
    
    # Input Section
    st.markdown('<div class="subheader">Enter your measured value below:</div>', unsafe_allow_html=True)
    
    input_number = st.text_input(
        "Enter number",
        placeholder="eg. 0.004560 or 3.20e-4",
        label_visibility="collapsed"
    )
    
    st.markdown('<div class="example-text">eg. 0.004560 or 3.20e-4</div>', unsafe_allow_html=True)
    
    # Calculate Button
    if st.button("Calculate Sig Figs", use_container_width=True):
        input_number = input_number.strip()
        
        if not input_number:
            st.error("Please enter a number")
        else:
            try:
                # Remove any whitespace
                input_number_clean = input_number.replace(" ", "")
                
                # Calculate significant figures
                sig_figs = count_significant_figures(input_number_clean)
                rounded_number = round_to_significant_figures(input_number_clean, sig_figs)
                
                # Display results
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.markdown('<div class="result-header">Result</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color: #64ffda;">Significant Figures: {sig_figs}</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color: #64ffda;">Rounded Value: {rounded_number}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
            except Exception as e:
                st.error("Error processing number")
    
    # Rules Section
    st.markdown('<div class="rules-box">', unsafe_allow_html=True)
    st.markdown('<div class="rules-header">Significant Figure Rules:</div>', unsafe_allow_html=True)
    
    rules = """
    💡 Non-zero digits are always significant.
    💡 Zeros between non-zero digits are significant.
    💡 Leading zeros are NOT significant.
    💡 Trailing zeros are significant only if there is a decimal point.
    💡 In scientific notation, the exponent does not affect significant figures.
    """
    
    st.markdown(rules)
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
