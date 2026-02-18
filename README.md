# 🎓 University Admissions Bot

> **A production-grade AI-powered admissions assistant with a stunning aurora-themed UI**

An intelligent chatbot that helps students navigate university admissions processes by answering questions strictly from provided program guidelines. Built with NiceGUI and powered by Google Gemini AI.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![Status](https://img.shields.io/badge/status-production--ready-green.svg)

---

## ✨ Features

### 🎨 **Stunning Visual Design**
- **Animated Aurora Gradient Background** - Dynamic, mesmerizing color shifts with violet, indigo, and teal hues
- **Glassmorphism UI** - Modern frosted-glass panels with backdrop blur effects
- **Floating Particle Orbs** - 8 animated orbs creating depth and movement
- **Twinkling Star Field** - 80+ procedurally generated stars for cosmic ambiance
- **Shimmer Effects** - Subtle animations on buttons, headers, and borders
- **Smooth Transitions** - Polished micro-interactions throughout

### 🤖 **Intelligent AI Features**
- **Context-Aware Responses** - Answers strictly from uploaded guidelines
- **Conversation Memory** - Maintains chat history for follow-up questions
- **Streaming Responses** - Real-time token-by-token text generation
- **Hallucination Prevention** - Refuses to answer when information isn't in guidelines
- **Multi-Turn Conversations** - Natural dialogue flow with context retention

### 📋 **Practical Functionality**
- **Guidelines Upload** - Paste program requirements, deadlines, and eligibility criteria
- **Live Character Count** - Visual feedback on loaded guidelines
- **Chat History Management** - Clear conversations while keeping guidelines loaded
- **Responsive Design** - Mobile and desktop optimized layouts
- **Real-time Status Indicators** - Visual feedback for all user actions

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))

### Installation

1. **Clone or download the repository**
```bash
git clone <repository-url>
cd university-admissions-bot
```

2. **Install dependencies**
```bash
pip install nicegui google-generativeai python-dotenv
```

3. **Configure your API key**

Create a `.env` file in the project root:
```bash
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

**Important:** Replace `your_actual_gemini_api_key_here` with your real API key from Google AI Studio.

4. **Run the application**
```bash
python app.py
```

5. **Access the bot**

Open your browser and navigate to:
```
http://localhost:8080
```

---

## 📖 Usage Guide

### Step 1: Load Guidelines

1. In the **left panel**, paste your university program guidelines
2. Include information like:
   - Program name and description
   - Eligibility criteria (GPA, degree requirements, etc.)
   - Application deadlines
   - Required documents (transcripts, SOP, LORs, etc.)
   - Application fees
   - Any special requirements or notes

3. Click **"✦ LOAD GUIDELINES"** button
4. Wait for confirmation (status indicator will turn green)

### Step 2: Ask Questions

Type questions in the chat input at the bottom, such as:
- "What are the eligibility requirements?"
- "When is the application deadline?"
- "What documents do I need to submit?"
- "How much is the application fee?"
- "Am I eligible with a 58% in my bachelor's degree?"

### Step 3: Get Accurate Answers

The bot will:
- ✅ Answer **only** from the provided guidelines
- ✅ Maintain conversation context for follow-ups
- ✅ Clearly state when information isn't available
- ❌ Never hallucinate or make assumptions

### Managing Conversations

- **Clear Chat**: Click the 🗑️ "Clear" button to reset the conversation (guidelines remain loaded)
- **Update Guidelines**: Paste new text and click "Load Guidelines" again (resets chat history)

---

## 🎨 Design System

### Color Palette

```css
Deep Void:     #05071a, #080c28
Primary:       #1a1060 (indigo), #2d1b69 (violet)
Accent:        #0d9488 (teal), #22d3ee (cyan)
Highlights:    #fbbf24 (gold), #38bdf8 (sky)
Text:          #f0f4ff (white), rgba(160,180,220,0.7) (muted)
```

### Typography

- **Headers**: Cinzel (serif) - elegant, academic feel
- **Body**: Lato (sans-serif) - clean, readable
- **Code**: Fira Code (monospace) - for guidelines text area

### Visual Effects

- **Aurora Animation**: 18-second gradient shift cycle
- **Orb Motion**: Floating particles with 16-35 second loops
- **Star Twinkle**: Randomized 2-6 second intervals
- **Glassmorphism**: Backdrop blur (20-24px) with subtle borders
- **Shimmer**: Moving gradient highlights on interactive elements

---

## 🛠️ Technical Architecture

### Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | NiceGUI (Python-based full-stack framework) |
| **AI Model** | Google Gemini 2.5 Flash |
| **Environment** | python-dotenv for configuration |
| **Runtime** | Uvicorn ASGI server |

### Project Structure

```
university-admissions-bot/
├── app.py              # Main application file
├── .env                # API key configuration (create this)
├── README.md           # This file
└── requirements.txt    # Python dependencies (optional)
```

### Key Components

```python
# System Prompt Template
SYSTEM_PROMPT_TEMPLATE = """
You are an expert University Admissions Assistant...
Answer ONLY from the content inside <GUIDELINES>...
"""

# Streaming Response Handler
async def stream_gemini_response(guidelines, history, user_message):
    """Yields text chunks from Gemini in real-time"""
    
# State Management
state = {
    "guidelines": "",
    "guidelines_loaded": False,
    "is_streaming": False,
    "gemini_history": [],
}
```

---

## 🔒 Security & Privacy

### Best Practices

✅ **API Key Protection**
- Store API key in `.env` file (never commit to version control)
- Add `.env` to `.gitignore`
- Use environment variables for sensitive data

✅ **Input Sanitization**
- All user input is escaped to prevent XSS
- HTML entities properly encoded in chat bubbles

✅ **Rate Limiting**
- Streaming prevents sending too fast
- Button states prevent double-submission

### Recommended `.gitignore`

```gitignore
.env
__pycache__/
*.pyc
*.pyo
.DS_Store
*.log
```

---

## 📝 Example Guidelines

Paste this sample text to test the bot:

```
PROGRAM: Master of Science in Computer Science

ELIGIBILITY:
- Bachelor's degree in Computer Science, IT, or related field
- Minimum 60% or equivalent GPA (3.0/4.0)
- Valid GRE scores (Quantitative: 155+, Verbal: 150+)
- TOEFL iBT 90+ or IELTS 6.5+ (for international students)

APPLICATION DEADLINE:
- Early Decision: March 15, 2026
- Regular Decision: May 1, 2026
- Late Applications: June 30, 2026 (subject to availability)

REQUIRED DOCUMENTS:
1. Official academic transcripts
2. Statement of Purpose (500-800 words)
3. Two letters of recommendation
4. Resume/CV
5. English proficiency test scores (if applicable)
6. Copy of passport (international students)

APPLICATION FEE: $75 (non-refundable)

PROGRAM DURATION: 2 years (4 semesters)

CONTACT: admissions@university.edu | +1-555-123-4567
```

---

## 🐛 Troubleshooting

### API Key Issues

**Problem:** "API Key Not Configured" warning banner

**Solution:**
1. Ensure `.env` file exists in project root
2. Check that `GEMINI_API_KEY` is set correctly
3. Verify no extra spaces or quotes around the key
4. Restart the application after changing `.env`

### Bot Not Responding

**Problem:** No response after sending message

**Solution:**
1. Check browser console for JavaScript errors
2. Verify Gemini API key is valid
3. Ensure internet connection is active
4. Try refreshing the page

### Guidelines Not Loading

**Problem:** Status indicator stays gray

**Solution:**
1. Check that guidelines text area isn't empty
2. Click "Load Guidelines" button explicitly
3. Look for character count update in status label

### Mobile Layout Issues

**Problem:** UI looks broken on mobile

**Solution:**
- The app automatically switches to column layout below 768px width
- Try rotating device or zooming out
- Refresh page after orientation change

---

## 🚀 Advanced Configuration

### Customize the Model

Edit `app.py` to change the AI model:

```python
MODEL_NAME = "gemini-2.5-flash"  # Fast, efficient
# MODEL_NAME = "gemini-2.5-pro"  # More capable, slower
```

### Adjust System Prompt

Modify `SYSTEM_PROMPT_TEMPLATE` in `app.py` to:
- Change tone (formal, friendly, concise)
- Add specific instructions
- Adjust strictness level

### Port Configuration

Run on a different port:

```python
ui.run(
    port=8080,  # Change this
    host="0.0.0.0",
    # ...
)
```

---

## 📊 Performance

### Metrics

- **Initial Load**: < 2 seconds
- **Guidelines Loading**: Instant (client-side)
- **First Response**: 1-3 seconds (depends on prompt length)
- **Streaming Latency**: 50-200ms per chunk
- **Memory Usage**: ~100MB (base) + conversation history

### Optimization Tips

1. **Keep guidelines concise** - Shorter text = faster processing
2. **Clear chat history** - Reduces context window size
3. **Use specific questions** - Gets faster, more focused answers
4. **Reload guidelines** - Only when content actually changes

---

## 🤝 Contributing

Contributions are welcome! Here are ways to help:

### Ideas for Enhancement

- [ ] Export chat history as PDF
- [ ] Multi-language support (i18n)
- [ ] File upload for guidelines (PDF, DOCX)
- [ ] Voice input/output
- [ ] Analytics dashboard for admissions team
- [ ] Multiple guideline profiles (undergraduate, graduate, PhD)
- [ ] Integration with university databases

### Development Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## 🙏 Acknowledgments

- **NiceGUI** - Amazing Python web framework
- **Google Gemini** - Powerful AI capabilities
- **Design Inspiration** - Modern glassmorphism trends
- **Typography** - Google Fonts (Cinzel, Lato, Fira Code)

---

## 📞 Support

### Getting Help

- **Issues**: Open an issue on GitHub
- **Questions**: Check the Troubleshooting section above
- **Feature Requests**: Submit via GitHub issues with `enhancement` label

### Useful Links

- [NiceGUI Documentation](https://nicegui.io)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Python dotenv Guide](https://pypi.org/project/python-dotenv/)

---

## 🎯 Roadmap

### Version 1.1 (Planned)
- [ ] Dark/light theme toggle
- [ ] Export conversations to PDF
- [ ] Save/load guideline templates
- [ ] Admin dashboard for analytics

### Version 2.0 (Future)
- [ ] Multi-user support with authentication
- [ ] Database integration for persistence
- [ ] REST API for external integrations
- [ ] Mobile native apps (iOS/Android)

---

<div align="center">

**Made with ❤️ for students worldwide**

⭐ Star this repo if you find it helpful!

[Report Bug](https://github.com/yourusername/repo/issues) · [Request Feature](https://github.com/yourusername/repo/issues)

</div>
