<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Physics Significant Figures Analyzer</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0d1b2a 0%, #1b263b 50%, #415a77 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .app-container {
            background: rgba(13, 27, 42, 0.95);
            padding: 40px;
            border-radius: 20px;
            border: 1px solid #1e6091;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
            backdrop-filter: blur(10px);
            max-width: 500px;
            width: 100%;
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        .header h1 {
            background: linear-gradient(90deg, #64ffda, #4cc9f0);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            font-size: 28px;
            font-weight: bold;
            text-shadow: 0 2px 4px rgba(0, 0, 0, 0.3);
        }

        .input-section {
            margin-bottom: 25px;
        }

        .subheader {
            color: #ccd6f6;
            font-size: 16px;
            font-weight: 600;
            margin-bottom: 10px;
        }

        .input-field {
            width: 100%;
            padding: 15px;
            background: #1b263b;
            border: 2px solid #415a77;
            border-radius: 10px;
            color: #e6f1ff;
            font-size: 16px;
            transition: all 0.3s ease;
        }

        .input-field:focus {
            outline: none;
            border-color: #64ffda;
            box-shadow: 0 0 0 3px rgba(100, 255, 218, 0.1);
        }

        .example-text {
            color: #8892b0;
            font-size: 12px;
            font-style: italic;
            margin-top: 5px;
        }

        .calculate-btn {
            width: 100%;
            padding: 15px;
            background: linear-gradient(135deg, #64ffda 0%, #4cc9f0 100%);
            color: #0d1b2a;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
            transition: all 0.3s ease;
            margin-bottom: 25px;
        }

        .calculate-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(100, 255, 218, 0.4);
        }

        .result-box {
            background: rgba(27, 38, 59, 0.8);
            padding: 25px;
            border-radius: 15px;
            border: 1px solid #64ffda;
            margin-bottom: 25px;
            box-shadow: 0 8px 20px rgba(100, 255, 218, 0.1);
        }

        .result-header {
            color: #64ffda;
            font-size: 18px;
            font-weight: bold;
            text-align: center;
            margin-bottom: 15px;
        }

        .result-content {
            color: #e6f1ff;
            font-size: 16px;
            text-align: center;
            line-height: 1.6;
        }

        .success-text {
            color: #64ffda;
            font-weight: 600;
        }

        .rules-box {
            background: rgba(27, 38, 59, 0.8);
            padding: 25px;
            border-radius: 15px;
            border: 1px solid #4cc9f0;
            box-shadow: 0 8px 20px rgba(76, 201, 240, 0.1);
        }

        .rules-header {
            color: #4cc9f0;
            font-size: 18px;
            font-weight: bold;
            text-align: center;
            margin-bottom: 15px;
        }

        .rules-content {
            color: #ccd6f6;
            font-size: 14px;
            line-height: 1.8;
        }

        .rule-item {
            margin-bottom: 8px;
            padding-left: 5px;
        }

        .error {
            color: #ff6b6b;
            text-align: center;
            font-weight: 600;
        }

        /* Animation for results */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .fade-in {
            animation: fadeIn 0.5s ease-in-out;
        }
    </style>
</head>
<body>
    <div class="app-container">
        <div class="header">
            <h1>🔬 Physics Significant Figures Analyzer</h1>
        </div>
        
        <div class="input-section">
            <div class="subheader">Enter your measured value below:</div>
            <input type="text" id="numberInput" class="input-field" placeholder="eg. 0.004560 or 3.20e-4">
            <div class="example-text">Examples: 0.004560, 3.20e-4, 123.450, -0.00789</div>
        </div>
        
        <button class="calculate-btn" onclick="calculateSigFigs()">
            Calculate Significant Figures
        </button>
        
        <div class="result-box" id="resultBox" style="display: none;">
            <div class="result-header">📊 Analysis Results</div>
            <div class="result-content" id="result"></div>
        </div>
        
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
    </div>

    <script>
        function countSignificantFigures(number) {
            if (!number) return 0;

            number = number.replace(/\s/g, '');
            
            if (number.startsWith('+') || number.startsWith('-')) {
                number = number.substring(1);
            }
            
            if (number.toLowerCase().includes('e')) {
                const parts = number.toLowerCase().split('e');
                const coefficient = parts[0];
                return countSignificantFigures(coefficient);
            }
            
            const hasDecimal = number.includes('.');
            const withoutDecimal = number.replace('.', '');
            
            let firstNonZero = -1;
            for (let i = 0; i < withoutDecimal.length; i++) {
                if (withoutDecimal[i] !== '0') {
                    firstNonZero = i;
                    break;
                }
            }
            
            if (firstNonZero === -1) return 0;
            
            let lastNonZero = withoutDecimal.length - 1;
            if (!hasDecimal) {
                for (let i = withoutDecimal.length - 1; i >= firstNonZero; i--) {
                    if (withoutDecimal[i] !== '0') {
                        lastNonZero = i;
                        break;
                    }
                }
            }
            
            let count = 0;
            for (let i = firstNonZero; i <= lastNonZero; i++) {
                if (/\d/.test(withoutDecimal[i])) {
                    count++;
                }
            }
            
            return count;
        }

        function roundToSignificantFigures(number, significantFigures) {
            if (significantFigures <= 0) return "0";
            
            try {
                let value = parseFloat(number);
                if (value === 0) return "0";
                
                if (Math.abs(value) < 0.001 || Math.abs(value) >= 1e9) {
                    return value.toPrecision(significantFigures);
                } else {
                    const magnitude = Math.pow(10, significantFigures - 1 - Math.floor(Math.log10(Math.abs(value))));
                    const rounded = Math.round(value * magnitude) / magnitude;
                    
                    const decimalPlaces = Math.max(0, significantFigures - Math.floor(Math.log10(Math.abs(rounded))) - 1);
                    return rounded.toFixed(decimalPlaces);
                }
            } catch (e) {
                return "Invalid number";
            }
        }

        function calculateSigFigs() {
            const input = document.getElementById('numberInput').value.trim();
            const resultDiv = document.getElementById('result');
            const resultBox = document.getElementById('resultBox');
            
            if (!input) {
                resultBox.style.display = 'block';
                resultDiv.innerHTML = '<div class="error">⚠️ Please enter a number</div>';
                resultDiv.classList.add('fade-in');
                return;
            }
            
            try {
                const sigFigs = countSignificantFigures(input);
                const rounded = roundToSignificantFigures(input, sigFigs);
                
                resultBox.style.display = 'block';
                resultDiv.innerHTML = `
                    <div class="success-text">Significant Figures: ${sigFigs}</div>
                    <div class="success-text">Rounded Value: ${rounded}</div>
                `;
                resultDiv.classList.add('fade-in');
            } catch (e) {
                resultBox.style.display = 'block';
                resultDiv.innerHTML = '<div class="error">❌ Error processing number</div>';
                resultDiv.classList.add('fade-in');
            }
        }

        // Allow Enter key to trigger calculation
        document.getElementById('numberInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                calculateSigFigs();
            }
        });

        // Add input animation
        document.getElementById('numberInput').addEventListener('focus', function() {
            this.style.transform = 'scale(1.02)';
        });

        document.getElementById('numberInput').addEventListener('blur', function() {
            this.style.transform = 'scale(1)';
        });
    </script>
</body>
</html>
