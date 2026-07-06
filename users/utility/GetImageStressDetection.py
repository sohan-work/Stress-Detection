from django.conf import settings
from PyEmotion import *
import cv2 as cv
import os
import time
from datetime import datetime
import json
from collections import Counter

class ImageExpressionDetect:
    def getExpression(self,imagepath):
        filepath = os.path.join(settings.MEDIA_ROOT, imagepath)
        PyEmotion()
        er = DetectFace(device='cpu', gpu_id=0)
        # Open you default camera
        # img = cv.imread('test.jpg')
        # cap = cv.VideoCapture(0)
        # ret, frame = cap.read()
        frame, emotion = er.predict_emotion(cv.imread(filepath))
        cv.imshow('Alex Corporation', frame)
        cv.waitKey(0)
        print("Hola Hi",filepath,"Emotion is ",emotion)
        return emotion

    def getLiveDetect(self):
        print("Streaming Started")
        PyEmotion()
        er = DetectFace(device='cpu', gpu_id=0)
        # Open you default camera
        cap = cv.VideoCapture(0)
        while (True):
            ret, frame = cap.read()
            frame, emotion = er.predict_emotion(frame)
            cv.imshow('Press Q to Exit', frame)
            if cv.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
        cv.destroyAllWindows()

    def getLiveDetectWithSave(self, user_info):
        """
        Live detection that saves frames periodically to database
        user_info should contain: username, email, loginid
        """
        print("Streaming Started with Auto-Save")
        PyEmotion()
        er = DetectFace(device='cpu', gpu_id=0)
        # Open your default camera
        cap = cv.VideoCapture(0)
        
        # Check if camera opened successfully
        if not cap.isOpened():
            print("ERROR: Could not open camera. Please check if camera is available.")
            return [], None
        
        # Configuration
        save_interval = 5  # Save every 5 seconds
        last_save_time = time.time()
        session_start_time = time.time()
        frame_count = 0
        saved_images = []
        emotion_list = []  # Track all emotions detected
        
        # Generate unique session ID
        session_id = f"session_{user_info['loginid']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        print("Camera opened successfully. Press 'Q' to quit, 'S' to save manually.")
        
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("Warning: Could not read frame from camera")
                break
            
            try:
                frame_with_emotion, emotion = er.predict_emotion(frame)
            except Exception as e:
                print(f"Error predicting emotion: {str(e)}")
                # Use original frame if prediction fails
                frame_with_emotion = frame
                emotion = "Unknown"
            
            # Display instructions on the frame
            cv.putText(frame_with_emotion, 'Press Q to Exit | Press S to Save Now', 
                      (10, 30), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv.putText(frame_with_emotion, f'Last Emotion: {emotion}', 
                      (10, 60), cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv.putText(frame_with_emotion, f'Captures: {frame_count}', 
                      (10, 90), cv.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv.imshow('Live Stress Detection - Auto Saving', frame_with_emotion)
            
            # Auto-save every N seconds
            current_time = time.time()
            if current_time - last_save_time >= save_interval:
                saved_info = self._save_frame_to_db(frame, emotion, user_info, frame_count, session_id)
                if saved_info:
                    saved_images.append(saved_info)
                    emotion_list.append(emotion)
                    print(f"Auto-saved: {saved_info['filename']} - Emotion: {emotion}")
                last_save_time = current_time
                frame_count += 1
            
            # Handle key presses
            key = cv.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('s'):  # Manual save
                saved_info = self._save_frame_to_db(frame, emotion, user_info, frame_count, session_id)
                if saved_info:
                    saved_images.append(saved_info)
                    emotion_list.append(emotion)
                    print(f"Manually saved: {saved_info['filename']} - Emotion: {emotion}")
                frame_count += 1
        
        cap.release()
        cv.destroyAllWindows()
        
        # Calculate session duration
        session_duration = time.time() - session_start_time
        
        # Generate session summary
        if emotion_list:
            summary = self._generate_session_summary(
                user_info, session_id, emotion_list, session_duration
            )
            return saved_images, summary
        
        return saved_images, None
    
    def _save_frame_to_db(self, frame, emotion, user_info, frame_count, session_id):
        """
        Save a single frame to the database
        """
        try:
            # Create unique filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"live_capture_{user_info['loginid']}_{timestamp}_{frame_count}.jpg"
            filepath = os.path.join(settings.MEDIA_ROOT, 'live_captures', filename)
            
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            # Save the frame
            cv.imwrite(filepath, frame)
            
            # Import here to avoid circular imports
            from users.models import UserImagePredictinModel
            
            # Save to database with session_id in emotions field
            relative_path = f"live_captures/{filename}"
            emotion_with_session = f"{emotion}|{session_id}"
            db_entry = UserImagePredictinModel.objects.create(
                username=user_info['username'],
                email=user_info['email'],
                loginid=user_info['loginid'],
                filename=relative_path,
                emotions=emotion_with_session,
                file=relative_path
            )
            
            return {
                'filename': filename,
                'emotion': emotion,
                'id': db_entry.id
            }
        except Exception as e:
            print(f"Error saving frame: {str(e)}")
            return None
    
    def _generate_session_summary(self, user_info, session_id, emotion_list, duration_seconds):
        """
        Generate a comprehensive summary of the live session
        """
        try:
            # Import here to avoid circular imports
            from users.models import LiveSessionSummary
            
            # Count emotions
            emotion_counts = Counter(emotion_list)
            total_captures = len(emotion_list)
            
            # Get dominant emotion
            dominant_emotion = emotion_counts.most_common(1)[0][0]
            
            # Calculate percentages
            emotion_breakdown = {}
            for emotion, count in emotion_counts.items():
                percentage = (count / total_captures) * 100
                emotion_breakdown[emotion] = {
                    'count': count,
                    'percentage': round(percentage, 2)
                }
            
            # Define stress emotions
            stress_emotions = ['Angry', 'Fearful', 'Sad', 'Disgusted']
            positive_emotions = ['Happy', 'Surprised']
            neutral_emotions = ['Neutral']
            
            # Calculate stress level
            stress_count = sum(emotion_counts[e] for e in stress_emotions if e in emotion_counts)
            stress_percentage = (stress_count / total_captures) * 100
            
            # Determine stress level
            if stress_percentage >= 60:
                stress_level = "High"
            elif stress_percentage >= 30:
                stress_level = "Medium"
            else:
                stress_level = "Low"
            
            # Generate detailed analysis
            analysis = self._generate_analysis_text(
                dominant_emotion, emotion_breakdown, stress_level, 
                stress_percentage, total_captures
            )
            
            # Format duration
            minutes = int(duration_seconds // 60)
            seconds = int(duration_seconds % 60)
            duration_str = f"{minutes}m {seconds}s"
            
            # Save summary to database
            summary = LiveSessionSummary.objects.create(
                username=user_info['username'],
                email=user_info['email'],
                loginid=user_info['loginid'],
                session_id=session_id,
                total_captures=total_captures,
                dominant_emotion=dominant_emotion,
                emotion_breakdown=json.dumps(emotion_breakdown),
                stress_level=stress_level,
                stress_percentage=round(stress_percentage, 2),
                session_duration=duration_str,
                analysis=analysis
            )
            
            print(f"\n{'='*60}")
            print(f"SESSION SUMMARY GENERATED")
            print(f"{'='*60}")
            print(f"Session ID: {session_id}")
            print(f"Dominant Emotion: {dominant_emotion}")
            print(f"Stress Level: {stress_level} ({stress_percentage:.2f}%)")
            print(f"Total Captures: {total_captures}")
            print(f"{'='*60}\n")
            
            return summary
            
        except Exception as e:
            print(f"Error generating session summary: {str(e)}")
            return None
    
    def _generate_analysis_text(self, dominant_emotion, emotion_breakdown, 
                                stress_level, stress_percentage, total_captures):
        """
        Generate human-readable analysis text
        """
        analysis_parts = []
        
        # Introduction
        analysis_parts.append(
            f"During this session, {total_captures} images were captured and analyzed."
        )
        
        # Dominant emotion analysis
        analysis_parts.append(
            f"The dominant emotion detected was '{dominant_emotion}', "
            f"appearing in {emotion_breakdown[dominant_emotion]['percentage']:.1f}% of captures."
        )
        
        # Stress level interpretation
        if stress_level == "High":
            analysis_parts.append(
                f"⚠️ HIGH STRESS DETECTED: {stress_percentage:.1f}% of captured emotions "
                f"indicate stress (Angry, Fearful, Sad, Disgusted). "
                f"This employee may be experiencing significant work-related stress and "
                f"may benefit from stress management support or workload assessment."
            )
        elif stress_level == "Medium":
            analysis_parts.append(
                f"⚡ MODERATE STRESS: {stress_percentage:.1f}% of emotions suggest some stress. "
                f"While not critical, monitoring this employee's wellbeing is recommended. "
                f"Consider checking in about their workload and providing support resources."
            )
        else:
            analysis_parts.append(
                f"✓ LOW STRESS: Only {stress_percentage:.1f}% of captured emotions indicate stress. "
                f"This employee appears to be managing well emotionally. "
                f"Continue maintaining a supportive work environment."
            )
        
        # Emotion breakdown
        analysis_parts.append("\nEmotion Distribution:")
        for emotion, data in sorted(emotion_breakdown.items(), 
                                   key=lambda x: x[1]['count'], reverse=True):
            analysis_parts.append(
                f"  • {emotion}: {data['count']} captures ({data['percentage']:.1f}%)"
            )
        
        # Recommendations
        analysis_parts.append("\nRecommendations:")
        if stress_level == "High":
            analysis_parts.append("  1. Schedule a one-on-one meeting to discuss workload")
            analysis_parts.append("  2. Provide access to stress management resources")
            analysis_parts.append("  3. Consider workload redistribution")
            analysis_parts.append("  4. Monitor for signs of burnout")
        elif stress_level == "Medium":
            analysis_parts.append("  1. Keep an eye on workload and deadlines")
            analysis_parts.append("  2. Ensure regular breaks are being taken")
            analysis_parts.append("  3. Provide supportive communication channels")
        else:
            analysis_parts.append("  1. Maintain current support systems")
            analysis_parts.append("  2. Continue fostering positive work environment")
        
        return "\n".join(analysis_parts)
