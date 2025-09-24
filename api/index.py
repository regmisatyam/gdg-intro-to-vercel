from flask import Flask, jsonify

# Create Flask application instance
app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return '''
    <h1>Welcome to the GDG Event App!</h1>
    <p>This is a simple Flask application deployed on Vercel.</p>
    <ul>
        <li><a href="/about">About</a></li>
        <li><a href="/api/status">API Status</a></li>
    </ul>
    '''

# About route
@app.route('/about')
def about():
    return '''
    <h1>About</h1>
    <p>This is a simple Flask app created for the GDG event.</p>
    <p>Now running on Vercel!</p>
    <p><a href="/">Go back to home</a></p>
    '''

# API endpoint
@app.route('/api/status')
def api_status():
    return jsonify({
        'status': 'success',
        'message': 'Flask app is running on Vercel!',
        'version': '1.0.0',
        'platform': 'Vercel'
    })

# Error handler for 404
@app.errorhandler(404)
def page_not_found(e):
    return '''
    <h1>Page Not Found</h1>
    <p>The page you're looking for doesn't exist.</p>
    <p><a href="/">Go back to home</a></p>
    ''', 404

# This is the entry point for Vercel
app = app

# For local development
if __name__ == '__main__':
    app.run(debug=True)