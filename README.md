## 🚀 How to Run the Project

### 🔹 1. Clone or Download the Project

Unzip or clone the project folder to your local machine.

### 🔹 2. Set Up Backend

1. Open a terminal and navigate to the `backend` folder:
   ```bash
   cd path/to/project/backend
   ```

2. Create your own virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:

   - **Windows:**
     ```bash
     venv\Scripts\activate
     ```

   - **Mac/Linux:**
     ```bash
     source venv/bin/activate
     ```

4. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

5. Run the Flask backend:
   ```bash
   python app.py
   ```

Your backend API will be available at:  
 `http://localhost:5000/api/news`

---

### 🔹 3. Open the Frontend

Just double-click `frontend.html` or open it in a browser.

> 🔁 It fetches news from the Flask backend running at `localhost:5000`.

---

## ❗ Notes

- If CORS errors occur, add the following to `app.py`:
  ```python
  from flask_cors import CORS
  CORS(app)
  ```

---

