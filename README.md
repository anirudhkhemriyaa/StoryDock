# StoryDock 📝✨
A clean and modern full-stack blogging platform where ideas can dock, grow, and travel.

StoryDock is a dynamic full-stack blogging platform designed with a distraction-free dark user interface. It allows users to write, explore, and interact with blogs across different topics such as tech, finance, sports, lifestyle, and personal reflections.

The platform adapts to users with features like trending posts, smart filters, and personalized blog views — offering a smooth and intuitive reading experience.


## ✨ Features

- 🔐 User Authentication (Register / Login)
- 📝 Create, Read, Edit & Delete blog posts
- 👍 Like & Dislike system
- 📈 Trending Blogs based on weekly likes
- 🔍 Smart Search & Filters (category, date, likes, etc.)
- 🖼️ Image Upload Support (Pillow)
- 🌙 Clean, minimal Dark UI
- 📱 Fully Responsive (Mobile + Desktop)
## 🧩 Tech Stack

| Category | Technology Used |
|---------|-----------------|
| **Backend** | ![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)  |
| **Frontend** | ![Bootstrap](https://img.shields.io/badge/Bootstrap-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white) + Jinja Templates |
| **Language** | ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) |
| **Database** | ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white) |
| **Image Handling** | ![Pillow](https://img.shields.io/badge/Pillow-8C3D7A?style=for-the-badge&logo=python&logoColor=white) |
| **Authentication** | Django Authentication System |
| **Version Control** | ![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white) |
| **Editor** | ![VS Code](https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge&logo=visual-studio-code&logoColor=white) |


## ⚙️ Installation & Setup

1. Clone the repository  
   `git clone https://github.com/<your-username>/StoryDock.git`

2. Create & activate virtual environment  
   `python -m venv venv`  
   `source venv/bin/activate` (Linux/Mac)  
   `venv\Scripts\activate` (Windows)

3. Install dependencies  
   `pip install -r requirements.txt`

4. Create a `.env` file and add your database + SECRET_KEY

5. Apply migrations  
   `python manage.py migrate`

6. Run the server  
   `python manage.py runserver`

Open in browser:  
`http://127.0.0.1:8000/`
