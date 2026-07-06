from django.shortcuts import render, HttpResponse
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.http import StreamingHttpResponse, JsonResponse
from django.views.decorators.gzip import gzip_page

from .forms import UserRegistrationForm
from .models import UserRegistrationModel, UserImagePredictinModel
from .utility.GetImageStressDetection import ImageExpressionDetect
from .utility.MyClassifier import KNNclassifier

from subprocess import Popen, PIPE
import subprocess
from datetime import datetime
# --------- NEW IMPORTS FOR LIVE STREAMING ---------
import cv2
import time
import uuid
import numpy as np
from collections import Counter
import json

from keras.models import Sequential
from keras.layers import Dense, Dropout, Flatten, Conv2D, MaxPooling2D

# ----------------- EMOTION MODEL SETUP -----------------
emotion_dict = {
    0: "Angry",
    1: "Disgusted",
    2: "Fearful",
    3: "Happy",
    4: "Neutral",
    5: "Sad",
    6: "Surprised"
}

# Haarcascade file must be in your project root or give full path
facecasc = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

_model = None


def get_model():
    """
    Lazy-load the Keras model once and reuse.
    Architecture should match your kerasmodel.py and use model.h5 weights.
    """
    global _model
    if _model is None:
        model = Sequential()
        model.add(Conv2D(32, (3, 3), activation='relu', input_shape=(48, 48, 1)))
        model.add(Conv2D(64, (3, 3), activation='relu'))
        model.add(MaxPooling2D((2, 2)))
        model.add(Dropout(0.25))

        model.add(Conv2D(128, (3, 3), activation='relu'))
        model.add(MaxPooling2D((2, 2)))
        model.add(Conv2D(128, (3, 3), activation='relu'))
        model.add(MaxPooling2D((2, 2)))
        model.add(Dropout(0.25))

        model.add(Flatten())
        model.add(Dense(1024, activation='relu'))
        model.add(Dropout(0.5))
        model.add(Dense(7, activation='softmax'))

        # Uses your existing model weights
        model.load_weights('model.h5')
        _model = model
    return _model


# --------- IN-MEMORY LIVE SESSION STORE (NO IMAGE SAVING) ---------
LIVE_SESSIONS = {}
CAPTURE_DURATION = 20  # seconds for live detection

# -------------------------------------------------------
# EXISTING VIEWS (REGISTER / LOGIN / HOME)
# -------------------------------------------------------


def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            print("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginname')
        pswd = request.POST.get('pswd')
        print("Login ID = ", loginid, ' Password = ', pswd)
        try:
            check = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)
            status = check.status
            print('Status is = ', status)
            if status == "activated":
                request.session['id'] = check.id
                request.session['loggeduser'] = check.name
                request.session['loginid'] = loginid
                request.session['email'] = check.email
                print("User id At", check.id, status)
                return render(request, 'users/UserHome.html', {})
            else:
                messages.success(request, 'Your Account Not at activated')
                return render(request, 'UserLogin.html')
        except Exception as e:
            print('Exception is ', str(e))
            pass
        messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})


def UserHome(request):
    return render(request, 'users/UserHome.html', {})

# -------------------------------------------------------
# IMAGE UPLOAD FLOW (UNCHANGED)
# -------------------------------------------------------


def UploadImageForm(request):
    loginid = request.session['loginid']
    data = UserImagePredictinModel.objects.filter(loginid=loginid)
    return render(request, 'users/UserImageUploadForm.html', {'data': data})


def UploadImageAction(request):
    image_file = request.FILES['file']

    # let's check if it is a jpg file
    if not image_file.name.endswith('.jpg'):
        messages.error(request, 'THIS IS NOT A JPG  FILE')

    fs = FileSystemStorage()
    filename = fs.save(image_file.name, image_file)
    uploaded_file_url = fs.url(filename)

    obj = ImageExpressionDetect()
    emotion = obj.getExpression(filename)

    username = request.session['loggeduser']
    loginid = request.session['loginid']
    email = request.session['email']

    UserImagePredictinModel.objects.create(
        username=username,
        email=email,
        loginid=loginid,
        filename=filename,
        emotions=emotion,
        file=uploaded_file_url
    )

    data = UserImagePredictinModel.objects.filter(loginid=loginid)
    return render(request, 'users/UserImageUploadForm.html', {'data': data})


def UserEmotionsDetect(request):
    if request.method == 'GET':
        imgname = request.GET.get('imgname')
        obj = ImageExpressionDetect()
        emotion = obj.getExpression(imgname)  # not used but kept for logic
        loginid = request.session['loginid']
        data = UserImagePredictinModel.objects.filter(loginid=loginid)
        return render(request, 'users/UserImageUploadForm.html', {'data': data})

# -------------------------------------------------------
# NEW LIVE CAMERA FLOW (20s, NO IMAGE SAVING)
# -------------------------------------------------------


def UserLiveCameDetect(request):
    """
    New live capture entry:
    - Creates a live session (no DB write, no image saving)
    - Renders UserLiveHome.html with a session_id
    - Frontend will call /live/video/<session_id>/ and /live/report/<session_id>/
    """
    # basic user info if you want to display later
    user_info = {
        'username': request.session.get('loggeduser', 'Unknown'),
        'email': request.session.get('email', 'Unknown'),
        'loginid': request.session.get('loginid', 'Unknown')
    }

    session_id = str(uuid.uuid4())
    LIVE_SESSIONS[session_id] = {
        "start_time": time.time(),
        "emotion_counts": Counter(),
        "finished": False,
        "user_info": user_info,
    }

    # You can still pass extra flags for compatibility if template uses them
    context = {
        'session_id': session_id,
        'saved_count': 0,
        'has_summary': False,
        'summary': None,
        'error': False,
        'message': 'Click the button to start 20-second live detection. No images will be saved.'
    }

    return render(request, 'users/UserLiveHome.html', context)


def _gen_frames(session_id):
    """
    Generator that reads webcam frames, detects faces, predicts emotion,
    updates in-memory counts, and streams JPEG frames to the browser.

    IMPORTANT: No frames are saved to disk or DB.
    """
    if session_id not in LIVE_SESSIONS:
        return

    model = get_model()
    cap = cv2.VideoCapture(0)

    # 🔄 Reset session stats every time we start streaming
    start_time = time.time()
    LIVE_SESSIONS[session_id]["start_time"] = start_time
    LIVE_SESSIONS[session_id]["emotion_counts"] = Counter()
    LIVE_SESSIONS[session_id]["finished"] = False

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = facecasc.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

            for (x, y, w, h) in faces:
                roi_gray = gray[y:y + h, x:x + w]
                cropped_img = cv2.resize(roi_gray, (48, 48))
                cropped_img = np.expand_dims(np.expand_dims(cropped_img, -1), 0)
                cropped_img = cropped_img / 255.0

                prediction = model.predict(cropped_img, verbose=0)
                maxindex = int(np.argmax(prediction))
                emotion = emotion_dict[maxindex]

                LIVE_SESSIONS[session_id]["emotion_counts"][emotion] += 1

                cv2.rectangle(frame, (x, y - 30), (x + w, y + h + 10), (255, 0, 0), 2)
                cv2.putText(frame, emotion, (x + 5, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.9,
                            (255, 255, 255), 2, cv2.LINE_AA)

            ret, buffer = cv2.imencode('.jpg', frame)
            if not ret:
                break
            frame_bytes = buffer.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

            if time.time() - start_time > CAPTURE_DURATION:
                LIVE_SESSIONS[session_id]["finished"] = True
                break
    finally:
        cap.release()


@gzip_page
def video_feed(request, session_id):
    """
    Endpoint for <img src="..."> to stream the webcam as MJPEG.
    """
    if session_id not in LIVE_SESSIONS:
        return HttpResponse("Invalid session", status=400)

    return StreamingHttpResponse(
        _gen_frames(session_id),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )


def live_report(request, session_id):
    session = LIVE_SESSIONS.get(session_id)
    if not session:
        return JsonResponse({"error": "invalid_session"}, status=400)

    if not session["finished"]:
        # still capturing
        return JsonResponse({"ready": False})

    counts = session["emotion_counts"]
    total = sum(counts.values()) or 1

    # percentages as plain numbers
    percentages = {
        emotion: round(count * 100.0 / total, 1)
        for emotion, count in counts.items()
    }

    dominant = max(counts, key=counts.get) if counts else "Neutral"

    # 🕒 human-readable start time
    start_ts = session.get("start_time")
    if start_ts:
        start_time_str = datetime.fromtimestamp(start_ts).strftime("%Y-%m-%d %H:%M:%S")
    else:
        start_time_str = None

    # 👉 build the structure that the template expects:
    #    {"Neutral": {"count": 3, "percentage": 66.7}, ...}
    breakdown_struct = {}
    for emotion, count in counts.items():
        perc = percentages.get(emotion, 0.0)
        breakdown_struct[emotion] = {
            "count": int(count),
            "percentage": float(perc),
        }

    # 👉 compute stress percentage & level (simple heuristic)
    stress_emotions = ["Angry", "Fearful", "Sad", "Disgusted"]
    stress_count = sum(counts.get(e, 0) for e in stress_emotions)
    stress_pct = round(stress_count * 100.0 / total, 2) if total else 0.0

    if stress_pct >= 66:
        stress_level = "High"
    elif stress_pct >= 33:
        stress_level = "Medium"
    else:
        stress_level = "Low"

    # 👉 nice string duration like "0m 20s"
    minutes = CAPTURE_DURATION // 60
    seconds = CAPTURE_DURATION % 60
    session_duration_str = f"{minutes}m {seconds:02d}s"

    # 👉 simple analysis text for the "Analysis" box
    if stress_level == "High":
        analysis_text = (
            "Your stress level during this session appears HIGH. "
            "Consider taking a short break, deep breathing, or a quick walk."
        )
    elif stress_level == "Medium":
        analysis_text = (
            "Your stress level during this session appears MEDIUM. "
            "Some mild stress is normal, but mindful relaxation can help."
        )
    else:
        analysis_text = (
            "Your stress level during this session appears LOW. "
            "Great! Keep maintaining healthy work and relaxation habits."
        )

    # 👉 Save ONE summary row to LiveSessionSummary (no images)
    if not session.get("saved_summary"):
        try:
            from users.models import LiveSessionSummary  # avoid circular import

            user_info = session.get("user_info", {})
            loginid = user_info.get("loginid", "")
            username = user_info.get("username", "")
            email = user_info.get("email", "")

            LiveSessionSummary.objects.create(
                session_id=session_id,
                loginid=loginid,
                username=username,
                email=email,
                total_captures=total,
                dominant_emotion=dominant,
                stress_level=stress_level,
                stress_percentage=stress_pct,
                session_duration=session_duration_str,
                emotion_breakdown=json.dumps(breakdown_struct),
                analysis=analysis_text,
            )
            session["saved_summary"] = True  # so repeat /report polls don’t create duplicates
        except Exception as e:
            # log error but don't break front-end
            print("Error saving LiveSessionSummary:", e)

    # JSON back to the live page (simple form)
    return JsonResponse({
        "ready": True,
        "duration": CAPTURE_DURATION,
        "total_frames": total,
        "dominant_emotion": dominant,
        "counts": dict(counts),
        "percentages": percentages,
        "start_time": start_time_str,
        "stress_level": stress_level,
        "stress_pct": stress_pct,
    })


# -------------------------------------------------------
# EXISTING KERAS MODEL (SUBPROCESS) LIVE VIEW (UNCHANGED)
# -------------------------------------------------------


def UserKerasModel(request):
    # Still runs your standalone kerasmodel.py script if you need it.
    subprocess.call("python kerasmodel.py --mode display")
    return render(request, 'users/UserLiveHome.html', {})


# -------------------------------------------------------
# KNN RESULTS (UNCHANGED)
# -------------------------------------------------------


def UserKnnResults(request):
    obj = KNNclassifier()
    df, accuracy, classificationerror, sensitivity, Specificity, fsp, precision = obj.getKnnResults()
    df.rename(
        columns={'Target': 'Target', 'ECG(mV)': 'Time pressure', 'EMG(mV)': 'Interruption',
                 'Foot GSR(mV)': 'Stress', 'Hand GSR(mV)': 'Physical Demand',
                 'HR(bpm)': 'Performance', 'RESP(mV)': 'Frustration', },
        inplace=True)
    data = df.to_html()
    return render(request, 'users/UserKnnResults.html',
                  {'data': data, 'accuracy': accuracy, 'classificationerror': classificationerror,
                   'sensitivity': sensitivity, "Specificity": Specificity, 'fsp': fsp, 'precision': precision})


# -------------------------------------------------------
# PREVIOUS LIVE CAPTURE VIEWS (STILL THERE BUT WON'T BE FED BY NEW FLOW)
# -------------------------------------------------------


def UserLiveCapturesView(request):
    """View to show all live captured images for the logged-in user"""
    loginid = request.session.get('loginid')
    # Filter only live captured images (those with 'live_capture' in filename)
    data = UserImagePredictinModel.objects.filter(
        loginid=loginid,
        filename__contains='live_capture'
    ).order_by('-cdate')
    return render(request, 'users/UserLiveCapturesView.html', {'data': data})


def UserSessionSummaries(request):
    """View to show all session summaries for the logged-in user"""
    from users.models import LiveSessionSummary
    import json

    loginid = request.session.get('loginid')
    summaries = LiveSessionSummary.objects.filter(loginid=loginid).order_by('-cdate')

    # Parse JSON data and get images for each summary
    for summary in summaries:
        try:
            summary.emotion_breakdown_data = json.loads(summary.emotion_breakdown)
        except:
            summary.emotion_breakdown_data = {}

        # Get all images from this session
        session_images = UserImagePredictinModel.objects.filter(
            loginid=loginid,
            emotions__contains=summary.session_id
        ).order_by('cdate')

        # Extract just the emotion from "emotion|session_id" format
        for img in session_images:
            img.emotion_only = img.emotions.split('|')[0] if '|' in img.emotions else img.emotions

        summary.captured_images = session_images

    return render(request, 'users/UserSessionSummaries.html', {'summaries': summaries})
