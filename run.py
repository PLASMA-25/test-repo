"""
Quick start script to run the application
"""

if __name__ == '__main__':
    from app.main import main
    app = main()
    app.run(debug=True, host='0.0.0.0', port=5000)
