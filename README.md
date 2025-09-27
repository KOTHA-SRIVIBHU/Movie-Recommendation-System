# Movie Recommendation System (Content-Based)

This is a simple Flask-based web application that provides movie recommendations using a content-based filtering approach. It analyzes movie features like genres, keywords, cast, and overview to find titles highly similar to a user's input movie.

## 🚀 Features

- **Content-Based Filtering**: Utilizes Cosine Similarity on a Bag-of-Words (vectorized features) model to find similar movies.
- **Data Preprocessing**: Cleans and processes raw movie metadata (TMDB 5000 dataset), including extracting primary cast, director, and applying Stemming for better feature matching.
- **Flask Web UI**: A simple, responsive web interface built with Tailwind CSS allows users to input a movie title and view the top 5 recommendations.
- **Robustness**: Includes error handling for cases where the input movie is not found in the dataset.

## ⚙️ Setup and Installation

Follow these steps to get the project running locally.

### Prerequisites

You need Python 3.x installed on your system.

1. **Clone the repository**  
   # Assuming you have a git repository. If not, skip this step.  
   ```bash
   git clone https://github.com/KOTHA-SRIVIBHU/Movie-Pred.git
   cd movie-recommendation-system
   ```

2. **Prepare Data Files**  
   Ensure the following two CSV files from the TMDB 5000 dataset are placed in the root directory alongside `book.py`:  
   - `tmdb_5000_movies.csv`  
   - `tmdb_5000_credits.csv`

3. **Setup Virtual Environment**  
   It's highly recommended to use a virtual environment to manage dependencies:  
   ```bash
   python -m venv venv
   ```  
   # Activate the environment (Linux/macOS)  
   ```bash
   source venv/bin/activate
   ```  
   # Activate the environment (Windows)  
   ```bash
   .\venv\Scripts\activate
   ```

4. **Install Dependencies**  
   Install all required Python libraries (Flask, Pandas, scikit-learn, NLTK) using pip:  
   ```bash
   pip install flask pandas numpy scikit-learn nltk
   ```  
   # NLTK requires a one-time download for the stemmer to work:  
   ```bash
   python -c "import nltk; nltk.download('punkt')"
   ```

5. **Run the Application**  
   Start the Flask server:  
   ```bash
   python app.py
   ```  
   The application will typically be accessible at: http://127.0.0.1:5000/

## 📂 Project Structure

| File/Folder          | Description                                                                 |
|----------------------|-----------------------------------------------------------------------------|
| `app.py`            | The main Flask application. Handles routing, data loading, and rendering templates. |
| `book.py`           | Contains the core logic: data preparation (`prepare_data`) and the recommendation algorithm (`recommend`). |
| `templates/`        | Directory for HTML templates.                                               |
| `templates/index.html` | The single web page for inputting movies and displaying results (includes all Tailwind CSS). |
| `tmdb_5000_*.csv`   | The raw movie data files.                                                   |

## 📝 Core Technology

- **Backend**: Python 3, Flask
- **Data Processing**: Pandas, NumPy, scikit-learn
- **Algorithm**: Content-Based Filtering, Cosine Similarity
- **Frontend**: HTML5, Tailwind CSS (CDN)
- **Testing**: Selenium