# Head-Tracked Parallax Rendering

A real-time **perceptual depth experiment** that simulates 3D parallax using live head tracking.

Instead of rotating or translating an entire 3D object, this project anchors part of the geometry and applies **view-dependent vertex deformation** to create a strong depth illusion. The result is smoother, more realistic motion that mimics effects often seen in interactive art and AR demos.

---

## 🧠 Core Idea

Traditional 3D motion moves the whole object or camera, which can amplify noise and jitter.

This project takes a different approach:
- The **base face** of the object is fixed in world space
- The **front face** is dynamically deformed based on the viewer’s head position
- The brain interprets the relative motion as real depth

This technique improves perceptual realism while keeping motion smooth and stable.

---

## ✨ Features

- Real-time head tracking using a webcam
- Anchored base geometry (no global object motion)
- View-dependent parallax deformation
- Smooth and continuous animation
- Simple Python-based graphics pipeline

---

## 🛠 Tech Stack

- **Python**
- **OpenCV** — real-time face detection
- **Pygame** — window creation and event handling
- **PyOpenGL** — OpenGL rendering

---

## 📸 Demo

> Add a short GIF or video here showing the parallax effect while moving your head.

---

## 🚀 How It Works (High Level)

1. Webcam input is processed to detect the viewer’s face position
2. The face position is normalized into a view offset
3. Base vertices remain fixed
4. Front-face vertices are shifted proportionally to the view offset
5. Edges are rendered using OpenGL line primitives

No camera rotation or object translation is used for the effect.

---

## ▶️ How to Run

### Requirements

```bash
pip install pygame PyOpenGL PyOpenGL_accelerate opencv-python
```

### Run

```bash
python main.py
```

Make sure your webcam is accessible.

---

## 🧪 Why This Is Interesting

- Demonstrates how **relative motion** is more perceptually convincing than absolute motion
- Shows that depth can be simulated without full 3D transforms
- Highlights the interaction between human perception and graphics techniques

---

## 📚 Inspiration

- Anamorphic art
- Forced-perspective illusions
- View-dependent rendering techniques in AR/VR

---

## 🔮 Future Improvements

- Temporal smoothing for face tracking
- Shader-based vertex deformation
- Multi-layer depth planes
- Phone gyroscope support
- WebGL / Three.js version

---

## 📌 Notes

This project is intended as a **learning experiment** exploring perceptual graphics, not a physically accurate 3D renderer.

---

## 🧑‍💻 Author

**Arjun Pawar**

If you found this interesting, feel free to explore, fork, or reach out!

