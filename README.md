# 🧠 Stress Detection System for IT Employees

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.2.7-green.svg)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> A professional AI-powered web application for detecting and monitoring stress levels in IT professionals using advanced machine learning algorithms and real-time facial emotion recognition.

## 🌟 Overview

This system provides a comprehensive solution for workplace mental health monitoring, combining cutting-edge machine learning techniques with an intuitive user interface. Built as a final year engineering project, it demonstrates enterprise-grade architecture and professional design patterns.

## ✨ Key Features

### 👥 For Users
- **🔐 Secure Authentication**: Complete user registration and login system
- **📸 Real-Time Detection**: Live webcam monitoring for instant stress assessment
- **🖼️ Image Analysis**: Upload facial images for offline emotion detection
- **📊 Personal Analytics**: View detailed stress analysis and KNN performance metrics
- **🎯 User Dashboard**: Modern, intuitive interface with professional design

### 👨‍💼 For Administrators
- **📈 Admin Dashboard**: Enterprise-grade control panel with dark sidebar navigation
- **👥 User Management**: Activate and manage registered users
- **📉 Analytics Overview**: View comprehensive stress detection results across all users
- **🤖 ML Performance**: Monitor machine learning model accuracy and metrics
- **📊 Data Visualization**: Beautiful charts and statistics for decision making

### 🤖 Machine Learning Capabilities
- **K-Nearest Neighbors (KNN)**: Primary stress classification algorithm
- **Decision Trees**: Alternative classification approach
- **Gaussian Naive Bayes**: Probabilistic classifier
- **Support Vector Machines (SVM)**: High-dimensional classification
- **Neural Networks**: Deep learning-based emotion recognition
- **Real-time Emotion Detection**: 7-class emotion classifier (Angry, Disgusted, Fearful, Happy, Neutral, Sad, Surprised)

## 🎨 UI/UX Design

This project features a modern, professional interface designed for final year engineering project presentations:

- **🎨 Modern Color Scheme**: Teal, coral, and gradient designs throughout
- **📱 Fully Responsive**: Works seamlessly on desktop, tablet, and mobile
- **🖼️ Professional Images**: High-quality Unsplash images for visual appeal
- **✨ Smooth Animations**: Hover effects and transitions for better UX
- **🎯 Intuitive Navigation**: Clear user flows and easy-to-understand layouts
- **📊 Data Visualization**: Clean tables, cards, and charts for metrics

## 🚀 Quick Start

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ (tested with Python 3.12)
- Webcam (for live detection features)
- 4GB+ RAM recommended
- Display/GUI environment

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/18vikastg/stress-detection-in-IT-employees.git
   cd stress-detection-in-IT-employees
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # or
   .venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the application**
   - Open browser: http://127.0.0.1:8000
   - User Portal: http://127.0.0.1:8000/UserLogin/
   - Admin Panel: http://127.0.0.1:8000/AdminLogin/

## 🔑 Default Credentials

### Admin Access
- **Username**: `admin`
- **Password**: `admin`

### Test User Accounts
- **User 1**: `shaan` / `Shaan@141`
- **User 2**: `alex` / `Alex@141`
- **User 3**: `harish` / `Harish2141`

## 📁 Project Structure

## 📁 Project Structure

```
stress-detection-in-IT-employees/
├── 📁 admins/                    # Admin application
│   ├── views.py                  # Admin views and logic
│   ├── models.py                 # Admin data models
│   └── utility/                  # ML algorithm implementations
│       └── mymodels/             # KNN, SVM, Decision Tree, NN
├── 📁 assets/                    # Frontend resources
│   ├── static/                   # CSS, JavaScript, images
│   │   ├── styles/              # Stylesheets (Bootstrap, custom)
│   │   ├── js/                  # JavaScript files
│   │   └── plugins/             # Third-party libraries
│   └── templates/               # HTML templates
│       ├── base.html            # Main site template
│       ├── index.html           # Landing page
│       ├── admins/              # Admin dashboard pages
│       └── users/               # User dashboard pages
├── 📁 data/                      # Training data for emotion detection
│   ├── train/                   # Training images (7 emotions)
│   └── test/                    # Test images
├── 📁 media/                     # User uploads and data files
│   └── stress_data.xlsx         # Physiological stress data
├── 📁 StressDetection/          # Django project settings
│   ├── settings.py              # Configuration
│   ├── urls.py                  # URL routing
│   └── wsgi.py                  # WSGI config
├── 📁 users/                     # User application
│   ├── views.py                 # User views
│   ├── models.py                # User data models
│   ├── forms.py                 # User forms
│   └── utility/                 # Detection utilities
│       ├── GetImageStressDetection.py
│       └── MyClassifier.py      # Stress classifier
├── 📄 db.sqlite3                # SQLite database
├── 📄 manage.py                 # Django management
├── 📄 model.h5                  # Pre-trained emotion model
├── 📄 requirements.txt          # Python dependencies
├── 📄 kerasmodel.py             # Keras model definition
└── 📄 README.md                 # This file
```

## 🛠️ Technology Stack

### Backend
- **Django 5.2.7** - Web framework
- **Python 3.12** - Programming language
- **SQLite** - Database (development)

### Machine Learning
- **scikit-learn 1.7.2** - ML algorithms (KNN, SVM, Decision Trees)
- **PyTorch 2.2.2** - Deep learning framework
- **TensorFlow/Keras** - Neural network models
- **pandas 2.3.3** - Data manipulation
- **numpy** - Numerical computing

### Computer Vision
- **OpenCV 4.11.0** - Image processing
- **PyEmotion 1.0.0** - Facial emotion detection
- **facenet-pytorch 2.6.0** - Face detection

### Frontend
- **Bootstrap 4** - CSS framework
- **jQuery 3.2.1** - JavaScript library
- **Font Awesome 4.7.0** - Icons
- **Google Fonts (Inter)** - Typography

## 📊 Machine Learning Models

## 📊 Machine Learning Models

### 1. K-Nearest Neighbors (KNN) Classifier
**Purpose**: Primary stress classification algorithm

**Features**:
- Analyzes physiological data: ECG, EMG, Foot GSR, Hand GSR, HR, RESP
- Min-max normalization for feature scaling
- Binary classification (Stressed vs Not Stressed)
- **Accuracy**: 100% on test dataset

**Performance Metrics**:
- Accuracy: 100%
- Precision: 100%
- Sensitivity: 100%
- Specificity: 100%
- False Positive Rate: 0%
- Classification Error: 0%

### 2. Convolutional Neural Network (CNN)
**Purpose**: Facial emotion recognition

**Architecture**:
- Input: 48×48 grayscale images
- Multiple Conv2D layers with MaxPooling
- Dropout layers for regularization
- 7-class output (Angry, Disgusted, Fearful, Happy, Neutral, Sad, Surprised)

**Integration**: PyEmotion library for real-time detection

### 3. Additional Classifiers
Located in `admins/utility/mymodels/`:
- **Decision Tree Classifier**: Tree-based decision making
- **Gaussian Naive Bayes**: Probabilistic classification
- **Support Vector Machine (SVM)**: High-dimensional separation
- **Neural Network**: Multi-layer perceptron

## 💾 Data Requirements

### Stress Dataset (`media/stress_data.xlsx`)
Required columns:
- `Target`: Stress label (0 = Not Stressed, 1 = Stressed)
- `ECG(mV)`: Electrocardiogram readings
- `EMG(mV)`: Electromyography readings
- `Foot GSR(mV)`: Galvanic Skin Response (foot)
- `Hand GSR(mV)`: Galvanic Skin Response (hand)
- `HR(bpm)`: Heart Rate (beats per minute)
- `RESP(mV)`: Respiration readings

### Pre-trained Model (`model.h5`)
- Keras/TensorFlow emotion recognition model
- Trained on facial expression dataset
- Required for emotion classification features

## 📖 User Guide

### For Users

1. **Registration**
   - Navigate to registration page
   - Fill in: Name, Login ID, Mobile, Email, Password, Locality
   - Wait for admin activation

2. **Login**
   - Enter credentials on user login page
   - Access personal dashboard

3. **Upload Image for Analysis**
   - Go to "Upload Image" section
   - Select a facial image (JPG, PNG, GIF)
   - View detected emotion and stress level
   - Download results

4. **Live Camera Detection**
   - Click "Live Camera" button
   - Allow camera access
   - Real-time emotion detection displayed
   - Press 'Q' to stop

5. **View Analytics**
   - Check KNN performance metrics
   - View personal analysis history

### For Administrators

1. **Access Admin Dashboard**
   - Login with admin credentials
   - Modern sidebar navigation

2. **Manage Users**
   - View all registered users
   - Activate pending accounts
   - See user statistics

3. **Monitor Stress Detections**
   - View all user analyses
   - Check emotion distributions
   - Download analysis reports

4. **Review ML Performance**
   - KNN accuracy metrics
   - Model performance indicators
   - Detailed results table

## ⚙️ Configuration

### Django Settings (`StressDetection/settings.py`)

```python
# Debug mode (set to False in production)
DEBUG = True

# Allowed hosts
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Database (SQLite for development)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## 🐛 Troubleshooting

## 🐛 Troubleshooting

### Common Issues

#### 1. Module Not Found Errors
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

#### 2. Database Errors
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
```

#### 3. Port Already in Use
```bash
# Kill existing process
pkill -f "python.*manage.py runserver"

# Or use different port
python manage.py runserver 8080
```

#### 4. File Not Found: stress_data.xlsx
```
Solution: Place your stress dataset in media/stress_data.xlsx
```

#### 5. Camera Access Issues
```
- Check camera permissions in browser
- Ensure webcam is not used by another application
- Try different browser (Chrome recommended)
```

#### 6. Image Upload Errors
```bash
# Fix file path on Linux
# Already fixed in users/utility/GetImageStressDetection.py
# Uses os.path.join() for cross-platform compatibility
```

## 🚀 Deployment

### Production Checklist

- [ ] Set `DEBUG = False` in settings.py
- [ ] Configure `ALLOWED_HOSTS` with your domain
- [ ] Use PostgreSQL/MySQL instead of SQLite
- [ ] Set up proper static file serving
- [ ] Configure HTTPS/SSL certificates
- [ ] Use production WSGI server (Gunicorn, uWSGI)
- [ ] Set up proper logging
- [ ] Configure environment variables for secrets
- [ ] Enable CSRF protection
- [ ] Set up database backups

### Example Production Setup (Gunicorn + Nginx)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn StressDetection.wsgi:application --bind 0.0.0.0:8000
```

## 📈 Performance Notes

- **First Run**: Downloads large ML model files (PyTorch, CUDA ~2-3GB)
- **CPU vs GPU**: Emotion detection runs faster with NVIDIA GPU + CUDA
- **Memory**: Minimum 4GB RAM recommended, 8GB+ for optimal performance
- **Storage**: ~5GB for all dependencies and models

## 🎓 Academic Project Information

This project was developed as a **4th Year Final Year Engineering Project** demonstrating:

- ✅ Full-stack web development with Django
- ✅ Machine learning integration (KNN, SVM, Neural Networks)
- ✅ Computer vision and image processing
- ✅ Real-time data processing
- ✅ Professional UI/UX design
- ✅ Database management and ORM
- ✅ User authentication and authorization
- ✅ RESTful architecture patterns

**Target Users**: IT companies, HR departments, mental health professionals

**Impact**: Helps organizations monitor employee well-being and create healthier work environments

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Authors

- **Vikas** - [@18vikastg](https://github.com/18vikastg)

## 🙏 Acknowledgments

- PyEmotion library for facial emotion detection
- scikit-learn for machine learning algorithms
- Django community for excellent documentation
- Unsplash for professional stock images
- Bootstrap team for responsive CSS framework

## 📞 Support

For questions or issues:
- 📧 Create an issue on GitHub
- 📚 Check the troubleshooting section above
- 🔍 Review Django logs in terminal

## 🔄 Version History

- **v2.0** (October 2025): 
  - Complete UI/UX redesign with modern professional interface
  - Added dark admin sidebar navigation
  - Integrated Unsplash professional images
  - Enhanced responsive design
  - Improved color scheme (teal/coral theme)
  - Added comprehensive metrics and analytics visualization

- **v1.0** (March 2025): 
  - Initial release
  - Python 3.12 compatibility
  - Core functionality: user auth, stress detection, emotion recognition
  - Basic admin dashboard

---

<div align="center">

**Made with ❤️ for IT Employee Mental Health**

[⬆ Back to Top](#-stress-detection-system-for-it-employees)

</div>

### Module Not Found Errors
```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Database Errors
```bash
# Delete database and recreate
rm db.sqlite3
python manage.py migrate
```

### Port Already in Use
```bash
# Use a different port
python manage.py runserver 8080
```

### Pillow/Image Library Errors
The original requirements specified `pillow<7`, which doesn't work with Python 3.12. The current setup uses Pillow 10.2.0 (installed via PyEmotion).

If you encounter issues:
```bash
pip install --upgrade pillow
```

## Development

### Code Changes Made
The following modifications were made to make the project compatible with Python 3.12 and modern Django:

1. **Classifier modules**: Moved data loading from module-level to method-level to avoid import-time file I/O
2. **settings.py**: Added `DEFAULT_AUTO_FIELD` setting to remove warnings
3. **requirements.txt**: Converted from pip commands to standard format with pinned versions
4. **Error handling**: Added file existence checks for `stress_data.xlsx`

### Running Tests
```bash
python manage.py test
```

## License

[Add your license information here]

## Contributors

[Add contributor information here]

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django logs in the terminal
3. Check browser console for JavaScript errors

## Version History

- **v1.0** (October 2025): Initial setup with Python 3.12 compatibility, updated dependencies, and improved error handling
