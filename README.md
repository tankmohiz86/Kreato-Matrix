# Kreato Matrix - Digital Innovation Studio Website

A stunning, modern website for Kreato Matrix showcasing digital marketing, branding, and IT services with premium design aesthetics, particle animations, and smooth interactions.

## ✨ Features

- **Premium Design**: Beautiful typography with Playfair Display and Outfit fonts
- **Particle Animation**: Interactive particle background with connecting lines
- **Custom Cursor**: Smooth custom cursor with hover effects
- **Scroll Animations**: Elements animate into view as you scroll
- **Responsive Design**: Fully responsive across all devices
- **Smooth Interactions**: Hover effects, transitions, and micro-animations
- **Modern UI/UX**: Clean, professional interface with gradient accents

## 🎨 Design Highlights

- Elegant color palette with indigo primary and pink accents
- Floating orbs and cards with glassmorphism effects
- Timeline-based process visualization
- Portfolio grid with overlay effects
- Client testimonials section
- Interactive CTA forms
- Professional footer with social links

## 📁 Project Structure

```
kreato-matrix-website/
├── index.html          # Main HTML structure
├── styles.css          # Premium CSS styling with animations
├── script.js           # JavaScript for interactivity & particles
├── app.py             # Streamlit app for deployment
├── requirements.txt   # Python dependencies
└── README.md          # This file
```

## 🚀 Local Development

### Option 1: Simple HTML Preview

1. Open `index.html` directly in your browser
2. All files are linked and will work together

### Option 2: Streamlit Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. Open your browser to `http://localhost:8501`

## 📦 Deployment to Streamlit Cloud

### Step 1: Push to GitHub

1. Create a new repository on GitHub
2. Initialize git and push:

```bash
git init
git add .
git commit -m "Initial commit: Kreato Matrix website"
git branch -M main
git remote add origin https://github.com/yourusername/kreato-matrix.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with GitHub
3. Click "New app"
4. Select your repository: `yourusername/kreato-matrix`
5. Set main file path: `app.py`
6. Click "Deploy!"

Your website will be live at: `https://yourusername-kreato-matrix.streamlit.app`

## 🌐 Alternative Deployment Options

### Netlify
1. Push code to GitHub
2. Connect repository to Netlify
3. Deploy as static site (uses HTML/CSS/JS files directly)

### Vercel
1. Push code to GitHub
2. Import project to Vercel
3. Deploy with default settings

### GitHub Pages
1. Push code to GitHub
2. Go to Settings → Pages
3. Select branch and folder
4. Your site will be at `https://yourusername.github.io/kreato-matrix`

## 🎯 Sections Included

1. **Hero Section** - Eye-catching introduction with floating cards
2. **Services** - 6 comprehensive service offerings with hover effects
3. **Process** - 4-step timeline showing workflow
4. **Portfolio** - Featured projects with gradient backgrounds
5. **Testimonials** - Client reviews with star ratings
6. **CTA** - Email capture form with gradient background
7. **Footer** - Complete footer with links and social media

## 🎨 Customization

### Colors
Edit CSS variables in `styles.css`:
```css
:root {
    --primary: #6366f1;        /* Primary color */
    --accent: #ec4899;         /* Accent color */
    --secondary: #0f172a;      /* Dark color */
}
```

### Content
Edit text content directly in `index.html`:
- Company name and tagline
- Service descriptions
- Portfolio items
- Testimonials
- Contact information

### Fonts
Update Google Fonts link in `index.html` head section to change typography.

## 📱 Responsive Breakpoints

- Desktop: 1200px+
- Tablet: 768px - 1199px
- Mobile: < 768px

## 🔧 Technologies Used

- HTML5
- CSS3 (Custom Properties, Flexbox, Grid, Animations)
- Vanilla JavaScript (Particle System, Scroll Animations)
- Streamlit (Python deployment framework)
- Google Fonts (Playfair Display, Outfit)

## 📄 License

This project is open source and available for personal and commercial use.

## 🤝 Support

For issues or questions:
- Open an issue on GitHub
- Contact: hello@kreatomatrix.com

## 🎉 Credits

Designed and developed with ❤️ for Kreato Matrix
Premium UI/UX with modern web technologies

---

**Made with Claude AI** 🚀