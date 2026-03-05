# 📐 Tacheometric Surveying – Problem 7

> **Find the length of line CD using stadia tacheometer readings from two traverse stations.**

---

## 🤔 What is This Problem About?

Imagine you are a land surveyor standing in a field. You have two known points on the ground — **Station A** and **Station B** — and you know exactly where they are on a map (their coordinates). Your job is to figure out the distance between two *other* points, **C** and **D**, which you can't directly measure with a tape because there might be a river, a wall, or rough terrain in the way.

Instead, you use a special instrument called a **stadia tacheometer** — basically a fancy telescope with cross-hair lines that lets you measure distances optically just by looking through it and reading numbers off a staff (a graduated rod held upright at the target point). 🔭

---

## 🧩 Given Information

| From Station | To Point | Height of Instrument | Bearing | Vertical Angle | Staff Readings |
|:---:|:---:|:---:|:---:|:---:|:---:|
| **A** | **C** | 1.48 m | 126°30′ | +12°10′ (elevation) | 0.77, 1.60, 2.43 |
| **B** | **D** | 1.42 m | 184°45′ | −10°30′ (depression) | 0.86, 1.84, 2.82 |

- 📍 Coordinates of **A** = 112.8 m North, 106.4 m West  
- 📍 Coordinates of **B** = 198.5 m North, 292.6 m West  
- ⚙️ Instrument constant **k = 100** (anallatic lens, so additive constant = 0)

---

## 🔢 How is It Solved? (Step by Step)

### Step 1 — Calculate the Distance to Each Target 📏

The key tacheometric formula is:

```
Distance = k × Staff Intercept × cos²(Vertical Angle)
```

The **staff intercept** is simply the difference between the top and bottom hair readings on the staff.

- Distance **AC** = 100 × (2.43 − 0.77) × cos²(12°10′) ≈ **158.63 m**  
- Distance **BD** = 100 × (2.82 − 0.86) × cos²(10°30′) ≈ **189.49 m**

---

### Step 2 — Convert the Full Bearing to a Reduced Bearing 🧭

A bearing like 126°30′ means "126.5 degrees clockwise from North." We convert it to a simpler **quadrant form** so we can apply trigonometry easily:

- AC bearing 126°30′ → **S 53°30′ E** (South–East direction)  
- BD bearing 184°45′ → **S 4°45′ W** (South–West direction)

---

### Step 3 — Calculate Latitude & Departure 🗺️

**Latitude** = the North–South component of a line  
**Departure** = the East–West component of a line

```
Latitude  = Distance × cos(Reduced Bearing)
Departure = Distance × sin(Reduced Bearing)
```

| Line | Latitude | Departure |
|:---:|:---:|:---:|
| AC | −94.36 m (southward) | +127.52 m (eastward) |
| BD | −188.84 m (southward) | −15.69 m (westward) |

---

### Step 4 — Find Coordinates of C and D 📌

We now just add the latitude and departure to the known coordinates of the starting station:

- **C** = A + (Latitude AC, Departure AC)  
  → Northing of C = 112.82 − 94.36 = **18.44 m N**  
  → Easting of C = −106.4 + 127.52 = **+21.12 m E**

- **D** = B + (Latitude BD, Departure BD)  
  → Northing of D = 198.5 − 188.84 = **9.66 m N**  
  → Departure of D = −292.6 − 15.69 = **−308.29 m (Westing)**

---

### Step 5 — Calculate Length CD 📐

Now that we have the exact coordinates of both C and D, we use the **Pythagorean theorem**:

```
Length CD = √[(ΔEasting)² + (ΔNorthing)²]
          = √[(329.41)² + (8.78)²]
          ≈ 329.52 m
```

✅ **The length of line CD is approximately 329.52 m**

---

## 🖥️ About the Streamlit App

The interactive app (`tacheometric_surveying.py`) lets you:

- ✏️ **Edit any input** — station coordinates, staff readings, bearings, vertical angles, instrument constant
- 🔄 **See results update live** — every calculation recalculates the moment you change a value
- 📊 **View an interactive traverse plot** — shows points A, B, C, D and the line CD in a coordinate graph
- 📋 **Read the full step-by-step solution** — all intermediate values are shown clearly

---

## 🚀 How to Run

### Prerequisites

```bash
pip install streamlit matplotlib numpy pandas
```

### Launch the App

```bash
streamlit run tacheometric_surveying.py
```

Then open your browser at `http://localhost:8501` 🌐

---

## 📚 Key Concepts

| Term | Meaning |
|:---|:---|
| **Tacheometry** | Optical distance measurement using a telescope and graduated staff |
| **Staff Intercept (s)** | Top reading − Bottom reading on the staff |
| **Anallatic Lens** | A special lens that eliminates the additive constant (makes C = 0) |
| **Vertical Angle** | Angle above (+) or below (−) the horizontal |
| **Latitude** | North–South component of a survey line |
| **Departure** | East–West component of a survey line |
| **Traverse** | A series of connected survey lines with known directions |

---

*Built with ❤️ using Python & Streamlit*
