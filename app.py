from flask import Flask, request, render_template
from book import prepare_data, recommend
import sys
import os

app = Flask(__name__)

print("--- Starting Recommendation System Initialization ---")
# Load data and similarity matrix once when the server starts
newdf, similarity = prepare_data()

# Check if data loading was successful
if newdf is None:
    print("FATAL ERROR: Failed to load data. Please check book.py and data file paths.")
    sys.exit(1)
print("--- Recommendation System Ready ---")

@app.route('/')
def index():
    """Renders the main recommendation input page."""
    return render_template('index.html', movie_titles=newdf['title'].tolist())

@app.route('/recommend', methods=['POST'])
def get_recommendation():
    """Handles the form submission and returns movie recommendations."""
    movie_name = request.form.get('movie', '').strip()
    recommendations = None
    message = None
    input_movie = movie_name

    if not movie_name:
        message = "Please enter a movie name to get recommendations."
    else:
        try:
            # Check if movie exists before calling recommend
            if movie_name.lower() not in newdf['title'].str.lower().values:
                message = f"Movie '{movie_name}' not found in the database. Please check your spelling."
            else:
                recommendations = recommend(movie_name, newdf, similarity)
                # Successful recommendation, no message needed
        except Exception as e:
            # Catch unexpected errors during recommendation process
            print(f"An error occurred during recommendation for '{movie_name}': {e}")
            message = "An unexpected error occurred while processing your request."

    # Render the index page with the results or error message
    return render_template('index.html', 
                           recommendations=recommendations, 
                           input_movie=input_movie, 
                           message=message,
                           movie_titles=newdf['title'].tolist())

if __name__ == "__main__":
    # Running in debug mode is great for development
    app.run(debug=True)
