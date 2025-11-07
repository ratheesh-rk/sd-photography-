# 📁 Static Folders - Quick Visual Guide

## The Two Folders

```
Sd_photography/
│
├── core_app/
│   └── static/              ← 🎨 YOUR WORKSPACE (IN GIT)
│       ├── css/
│       ├── js/
│       ├── images/
│       └── videos/
│
└── staticfiles/             ← 📦 AUTO-GENERATED (NOT IN GIT)
    ├── admin/               ← Django admin files
    ├── css/                 ← Copied from core_app/static/css/
    ├── js/                  ← Copied from core_app/static/js/
    ├── images/              ← Copied from core_app/static/images/
    └── videos/              ← Copied from core_app/static/videos/
```

---

## Simple Explanation

### `core_app/static/` 🎨
**What:** Your original files  
**Edit:** ✅ YES - Edit here!  
**Git:** ✅ YES - Commit this  
**Created:** By you manually  
**Used:** Development (DEBUG=True)

### `staticfiles/` 📦
**What:** Collected copy for production  
**Edit:** ❌ NO - Never edit!  
**Git:** ❌ NO - Excluded  
**Created:** By `collectstatic` command  
**Used:** Production (DEBUG=False)

---

## The Magic Command

```bash
python manage.py collectstatic
```

**What it does:**
```
core_app/static/css/style.css  →  staticfiles/css/style.css
core_app/static/js/main.js     →  staticfiles/js/main.js
core_app/static/images/logo.jpg →  staticfiles/images/logo.jpg
+ Django admin files           →  staticfiles/admin/
```

---

## Your Workflow

### 1️⃣ Local Development
```bash
# Edit files here
nano core_app/static/css/style.css

# Test locally
python manage.py runserver
# Django serves from core_app/static/
```

### 2️⃣ Commit to Git
```bash
git add core_app/static/css/style.css
git commit -m "Update styles"
git push origin main
```

### 3️⃣ Deploy to EC2
```bash
# On EC2
git pull origin main
python manage.py collectstatic --noinput  # ← THE KEY STEP!
sudo systemctl restart sd_photography
```

---

## Why Two Folders?

**Development:**
- You're constantly changing files
- Django serves directly from `core_app/static/`
- Fast and easy

**Production:**
- Files need to be optimized
- All static files in one place
- WhiteNoise compresses and caches
- `staticfiles/` is that optimized collection

---

## Common Mistakes

### ❌ WRONG:
```bash
# Editing collected files
nano staticfiles/css/style.css  # ← Will be overwritten!

# Committing staticfiles to git
git add staticfiles/  # ← Don't do this!

# Forgetting to run collectstatic
git pull
sudo systemctl restart sd_photography  # ← Missing collectstatic!
```

### ✅ CORRECT:
```bash
# Edit source files
nano core_app/static/css/style.css  # ← Edit here!

# Commit source files
git add core_app/static/  # ← Commit this!

# Always run collectstatic
git pull
python manage.py collectstatic --noinput  # ← Don't forget!
sudo systemctl restart sd_photography
```

---

## Quick Test

### Check if you understand:

**Q: Where do I add a new image?**  
A: `core_app/static/images/`

**Q: Where does Django serve from in production?**  
A: `staticfiles/`

**Q: Do I commit staticfiles/ to git?**  
A: No! It's auto-generated

**Q: What command creates staticfiles/?**  
A: `python manage.py collectstatic`

**Q: When do I run collectstatic?**  
A: After every deployment (git pull)

---

## File Sizes Comparison

```bash
# Check sizes
du -sh core_app/static/
# Example: 45M

du -sh staticfiles/
# Example: 52M (includes Django admin + compressed versions)
```

`staticfiles/` is larger because it includes:
- Your files from `core_app/static/`
- Django admin static files
- Compressed versions (by WhiteNoise)

---

## The Bottom Line

```
┌─────────────────────────────────────────┐
│  YOU WORK HERE                          │
│  core_app/static/                       │
│  ✅ Edit files                          │
│  ✅ Commit to git                       │
└─────────────────────────────────────────┘
                  ↓
         python manage.py collectstatic
                  ↓
┌─────────────────────────────────────────┐
│  DJANGO SERVES FROM HERE (PRODUCTION)   │
│  staticfiles/                           │
│  ❌ Don't edit                          │
│  ❌ Don't commit                        │
└─────────────────────────────────────────┘
```

---

## Remember

1. **Edit:** `core_app/static/`
2. **Commit:** `core_app/static/`
3. **Deploy:** Run `collectstatic`
4. **Serve:** From `staticfiles/`

**That's it!** 🎉
