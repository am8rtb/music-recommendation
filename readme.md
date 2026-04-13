# Music Recommendation System 🎵

A simple Python project that recommends songs to users based on their music genre preferences.

## 📌 How it works

The program reads data from two text files:
- `Music.txt`
- `Users.txt`

It matches each user with songs that contain at least one of their preferred genres.

---

## 📂 File Format

### Music.txt
Each line:
title;artist;genre1;genre2;genre3

Example:
Shape of You;Ed Sheeran;pop;dance
Blinding Lights;The Weeknd;pop;synthwave

---

### Users.txt
Each line:
username;preference1;preference2

Example:
Ali;pop;rock
Sara;jazz;blues

---

## ▶️ How to run

python main.py

---

## 📊 Output

- User name  
- List of recommended songs  
- Number of songs  

---

## 🧠 Concepts used

- File handling  
- Lists & dictionaries  
- String processing  
- Functions  

---

## 🚀 Future improvements

- Remove duplicate songs  
- Add more user preferences  
- Build a GUI  
- Save results to a file  