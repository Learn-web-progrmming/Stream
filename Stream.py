import subprocess

def start_facebook_live(m3u8_url, stream_key):
    # إعداد رابط البث الخاص بفيسبوك
    rtmp_url = f"rtmps://live-api-s.facebook.com:443/rtmp/{stream_key}"

    # أمر ffmpeg
    # -re: القراءة بالسرعة الأصلية للفيديو (مهم جداً للبث المباشر)
    # -i: رابط المصدر
    # -c:v copy: نسخ كوديك الفيديو بدون إعادة ترميز لتوفير المعالج
    # -c:a aac: التأكد من أن الصوت بتنسيق AAC المتوافق مع فيسبوك
    # -f flv: التنسيق المطلوب للبث
    
    command = [
        'ffmpeg',
        '-re',                          
        '-i', m3u8_url,                 
        '-c:v', 'copy',                 
        '-c:a', 'aac',                  
        '-ar', '44100',                 
        '-ab', '128k',                  
        '-ac', '2',                     
        '-f', 'flv',                    
        rtmp_url
    ]

    try:
        print("جاري بدء البث على فيسبوك...")
        # تشغيل الأمر
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        print(f"حدث خطأ أثناء البث: {e}")
    except KeyboardInterrupt:
        print("\nتم إيقاف البث بواسطة المستخدم.")

# --- بيانات البث الخاصة بك ---
M3U8_LINK = "رابط_الملف_هنا.m3u8"
FB_STREAM_KEY = "مفتاح_البث_الخاص_بك_هنا"

if __name__ == "__main__":
    start_facebook_live(M3U8_LINK, FB_STREAM_KEY)
