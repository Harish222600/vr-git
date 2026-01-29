# How to Run the Cloths Virtual Try-On Project

There are two ways to run this project. **Method 1 is highly recommended** as it is easier and requires no local setup.

## Method 1: Google Colab (Recommended)

This method runs everything (backend processing + user interface) on Google's powerful GPUs. 

1.  **Open the Notebook**: Click this link to open the Gradio-enabled notebook:
    **[Open setup_gradio.ipynb in Colab](https://colab.research.google.com/github/SwayamInSync/clothes-virtual-try-on/blob/main/setup_gradio.ipynb)**
2.  **Set Runtime to GPU**:
    -   In the Colab menu, go to **Runtime** > **Change runtime type**.
    -   Select **T4 GPU** (or any available GPU).
3.  **Run All Cells**:
    -   Go to **Runtime** > **Run all**.
    -   Grant permissions if asked (it may ask to access Google Drive to download models).
4.  **Use the App**:
    -   Scroll to the bottom of the notebook.
    -   Once finished installing (can take ~5-10 mins), you will see a public **Gradio URL** (e.g., `https://xxxx.gradio.live`).
    -   Click that link to open the Try-On interface in your browser.

---

## Method 2: Local Frontend + Remote Backend (Advanced)

Use this if you specifically want to run the provided `client-side` website on your local machine.

### Part A: Start Backend (Colab)
1.  Open the [setup_ngrok.ipynb](https://colab.research.google.com/github/SwayamInSync/clothes-virtual-try-on/blob/main/setup_ngrok.ipynb) notebook.
2.  Set Runtime to **GPU**.
3.  Add your [Ngrok Authtoken](https://dashboard.ngrok.com/get-started/your-authtoken) in the designated cell.
4.  Run all cells. Copy the `http://xxxx.ngrok-free.app` URL generated at the end.

### Part B: Start Frontend (Local)
1.  Open a terminal in the `clothes-virtual-try-on-main` folder.
2.  Install requirements:
    ```bash
    pip install -r client-side/requirements.txt
    ```
3.  Run the app with the Backend URL you copied:
    -   **Windows (PowerShell)**:
        ```powershell
        $env:BACKEND_URL = "http://xxxx-ngrok-url..."
        python client-side/app.py
        ```
4.  Go to `http://127.0.0.1:5000` in your browser.
