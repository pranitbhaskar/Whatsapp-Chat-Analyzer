# 📊 WhatsApp Chat Analyzer

An **interactive WhatsApp Chat Analyzer** built using **Python and Streamlit** that converts exported WhatsApp chat files into clear, meaningful insights.  
It helps you understand conversation patterns, user activity, timelines, emojis, and word usage through clean visualizations.

Old data. New perspective.

---

## 🚀 Features

- 📈 Total messages, words, media, and links analysis  
- 👥 User-wise and overall chat statistics  
- 🗓️ Monthly and daily message timelines  
- 🕒 Activity heatmap (day vs hour)  
- 📊 Most active users in group chats  
- ☁️ Word cloud generation  
- 🔤 Most common words analysis  
- 😀 Emoji usage analysis with charts  
- ⚡ Interactive UI powered by Streamlit  

---

## 🛠️ Tech Stack

- Python  
- Streamlit  
- Pandas  
- Matplotlib  
- Seaborn  
- WordCloud  
- Emoji  
- URLExtract  

---

## 📂 Project Structure

```
├── app.py                  # Main Streamlit application
├── preprocessor.py         # Chat parsing & preprocessing logic
├── helper.py               # Analysis & visualization functions
├── chatting_stop_words.txt # Stop words for word analysis
├── README.md               # Project documentation
```

---

## 📥 Input Format

- Export WhatsApp chat **without media**
- File format: `.txt`
- Supports both **12-hour and 24-hour time formats**
- Works for **individual and group chats**

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/whatsapp-chat-analyzer.git
cd whatsapp-chat-analyzer
```

### 2️⃣ Install dependencies
```bash
pip install streamlit pandas matplotlib seaborn wordcloud emoji urlextract
```

### 3️⃣ Run the application
```bash
streamlit run app.py
```

The app will open automatically in your browser.

---

## 🧠 How It Works

1. Upload an exported WhatsApp chat file  
2. Chat data is cleaned and structured using regex and datetime parsing  
3. User messages and metadata are extracted  
4. Statistics and visual insights are generated  
5. Results are displayed through an interactive dashboard  

---

## ⚠️ Notes

- Media files are not required  
- Group notifications are handled separately  
- Large chats may take a few seconds to process  

---

## 📌 Future Improvements

- Sentiment analysis  
- Chat comparison between users  
- Downloadable reports  
- Cloud deployment  

---

## 🏁 Conclusion

This project demonstrates practical skills in **data preprocessing, analysis, visualization, and web app development** using Python and Streamlit.
