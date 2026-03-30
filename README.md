# showKadanes Visualizer

A Python-based visualization tool that illustrates the **"Baseline Shift"** intuition behind Kadane's Algorithm.

Instead of treating Kadane's as a dry mathematical formula, this project visualizes the algorithm as a series of decisions: **"When is my current streak so negative that I should reset my floor?"**

## The Intuition

Kadane's Algorithm finds the maximum subarray sum in $O(n)$ time. This visualizer shows this by:

  * **Cumulative Summing:** Tracking the progress of the subarray.
  * **The "Bankruptcy" Reset:** Drawing a new horizontal baseline whenever the sum drops below zero.
  * **Coordinate Shifting:** Each subsequent plot treats the previous reset point as the new "Zero," effectively "shifting the world up" to ignore past losses.

-----

## Installation & Setup

### For macOS / Linux

1.  **Clone the repo:**
    ```bash
    git clone https://github.com/SohamRShinde/showKadanes.git
    cd showKadanes
    ```
2.  **Create and Activate Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### For Windows

1.  **Clone the repo:**
    ```powershell
    git clone https://github.com/SohamRShinde/showKadanes.git
    cd showKadanes
    ```
2.  **Create and Activate Virtual Environment:**
    ```powershell
    python -m venv venv
    .\venv\Scripts\activate
    ```
3.  **Install Dependencies:**
    ```powershell
    pip install -r requirements.txt
    ```

-----

## Usage

To run the visualizer with the default test case:

```bash
python showKadanes.py
```

To test your own array, simply modify the call at the bottom of `showKadanes.py`:

```python
showKadanes([1, 2, -5, 4, -1, 7])
```

-----

## Visual Features

  * **Dynamic Subplots:** Automatically adjusts the figure height based on the number of "resets" in your data.
  * **Baseline Memory:** Dashed lines represent "ghosts" of previous reset points, allowing you to track the total vertical climb.
  * **Color Coding:** \* \<span style="color:seagreen"\>**Green**\</span\>: Positive contribution to the current streak.
      * \<span style="color:firebrick"\>**Red**\</span\>: Negative values (potential reset points).
  * **Floating UI:** Clean interface with hidden axes and labels for maximum focus on the data.