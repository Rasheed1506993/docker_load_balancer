# Load Balancer Project - مشروع موزع الأحمال

<div align="center">

![Load Balancer](https://img.shields.io/badge/Load%20Balancer-Weighted%20Round%20Robin-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.9+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green?style=for-the-badge&logo=flask)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=for-the-badge&logo=docker)

**مشروع تعليمي لبناء موزع أحمال باستخدام خوارزمية Weighted Round Robin**

[العربية](#-نظرة-عامة) • [English](#-overview) • [التوثيق](#-المتطلبات) • [البدء السريع](#-خطوات-التشغيل)

</div>

---

## 📋 نظرة عامة

مشروع تعليمي متكامل يوضح كيفية بناء موزع أحمال (Load Balancer) باستخدام خوارزمية **Weighted Round Robin** مع صفحة تسجيل دخول حديثة وثلاث خوادم وهمية باستخدام Docker.

### ✨ المميزات الرئيسية

- 🌐 **صفحة تسجيل دخول** بتصميم عصري مع Dark Mode و Glassmorphism
- 🔄 **موزع أحمال ذكي** مع خوارزمية Weighted Round Robin
- 🖥️ **ثلاث خوادم Flask** في حاويات Docker منفصلة
- 📤 **سكريبت اختبار** لإرسال 100 طلب وتحليل التوزيع
- 📊 **إحصائيات مباشرة** لمراقبة توزيع الطلبات
- 🌍 **دعم كامل للغة العربية** (RTL)

### 🎯 توزيع الأوزان

| الخادم | الوزن | النسبة المتوقعة | الطلبات (من 100) |
|--------|------|------------------|-------------------|
| Server-1 | 3 | 50.0% | ~50 |
| Server-2 | 2 | 33.3% | ~33 |
| Server-3 | 1 | 16.7% | ~17 |

---

## 🛠️ المتطلبات

### البرامج المطلوبة

- Python 3.9 أو أحدث
- Docker Desktop
- Docker Compose
- Git (للنشر على GitHub)
- متصفح ويب حديث

### المكتبات المطلوبة

```bash
Flask==3.0.0
Flask-CORS==4.0.0
requests==2.31.0
```

---

## 📁 هيكل المشروع

```
load_balancer/
├── web/                      # الواجهة الأمامية
│   ├── index.html           # صفحة تسجيل الدخول
│   ├── style.css            # ملف التنسيق
│   └── script.js            # منطق JavaScript
├── server/                   # خادم Flask
│   ├── app.py               # تطبيق Flask الرئيسي
│   └── requirements.txt     # مكتبات الخادم
├── load_balancer.py         # موزع الأحمال
├── client.py                # سكريبت الاختبار
├── Dockerfile               # صورة Docker
├── docker-compose.yml       # تكوين الحاويات
├── start.bat                # سكريبت Windows
├── start.sh                 # سكريبت Linux/Mac
└── README.md                # هذا الملف
```

---

## 🚀 خطوات التشغيل

### الطريقة السريعة (مستحسنة)

**Windows:**
```bash
cd load_balancer
start.bat
```

**Linux/Mac:**
```bash
cd load_balancer
chmod +x start.sh
./start.sh
```

### الطريقة اليدوية

#### 1️⃣ تثبيت المكتبات

```bash
pip install -r server/requirements.txt
pip install -r requirements.txt
```

#### 2️⃣ تشغيل الخوادم (Docker)

```bash
docker-compose up -d --build
```

انتظر حوالي 10 ثوانٍ حتى تصبح الحاويات جاهزة.

#### 3️⃣ تشغيل موزع الأحمال

في نافذة terminal جديدة:

```bash
python load_balancer.py
```

سيعمل على المنفذ 8080.

#### 4️⃣ اختبار المشروع

**اختبار يدوي:**

افتح المتصفح: `http://localhost:8080`

**اختبار آلي (100 طلب):**

في نافذة terminal جديدة:

```bash
python client.py
```

---

## 📊 كيف تعمل خوارزمية Weighted Round Robin؟

الخوارزمية توزع الطلبات بشكل دوري مع مراعاة الأوزان:

```
الأوزان: Server-1(3), Server-2(2), Server-3(1)
مجموع الأوزان: 6

توزيع أول 12 طلب:
Request #1-3   → Server-1 (Weight 3)
Request #4-5   → Server-2 (Weight 2)
Request #6     → Server-3 (Weight 1)
Request #7-9   → Server-1 (Weight 3)
Request #10-11 → Server-2 (Weight 2)
Request #12    → Server-3 (Weight 1)
```

---

## 🔍 التحقق من النتائج

### عرض إحصائيات موزع الأحمال

```bash
curl http://localhost:8080/stats
```

### فحص صحة الخوادم

```bash
# موزع الأحمال
curl http://localhost:8080/health

# الخوادم الفردية
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

### عرض حاويات Docker

```bash
docker-compose ps
```

### عرض سجلات الخوادم

```bash
# جميع الخوادم
docker-compose logs

# خادم محدد
docker-compose logs server1
```

---

## 🛑 إيقاف المشروع

```bash
# إيقاف موزع الأحمال
Ctrl + C

# إيقاف حاويات Docker
docker-compose down

# إيقاف وحذف كل شيء
docker-compose down --rmi all --volumes
```

---

## 🎨 لقطات الشاشة

### صفحة تسجيل الدخول

صفحة حديثة بتصميم Dark Mode مع:
- Glassmorphism effects
- Smooth animations
- RTL support للعربية
- Responsive design

### نتائج الاختبار

عند إرسال 100 طلب، ستحصل على:
- شريط تقدم مباشر
- إحصائيات مفصلة
- توزيع دقيق حسب الأوزان
- تقرير JSON كامل

---

## 🐛 حل المشاكل الشائعة

### المشكلة: الخوادم لا تعمل

```bash
# تحقق من حالة Docker
docker-compose ps

# أعد بناء الحاويات
docker-compose up --build --force-recreate
```

### المشكلة: المنفذ مستخدم

غير المنافذ في `docker-compose.yml` أو أوقف العمليات المستخدمة للمنافذ.

### المشكلة: خطأ في الاتصال

- تأكد من تشغيل موزع الأحمال على المنفذ 8080
- تأكد من تشغيل الخوادم الثلاثة
- تحقق من جدار الحماية

---

## 📚 المفاهيم المستخدمة

- **Load Balancing**: توزيع الطلبات على عدة خوادم
- **Weighted Round Robin**: خوارزمية توزيع بناءً على الأوزان
- **Docker Containers**: حاويات معزولة للخوادم
- **RESTful API**: واجهة برمجية للتواصل
- **CORS**: السماح بالطلبات من نطاقات مختلفة

---

## 🎓 الاستخدام التعليمي

هذا المشروع مناسب لـ:
- ✅ فهم مفهوم Load Balancing
- ✅ تعلم خوارزميات توزيع الأحمال
- ✅ التدريب على Docker
- ✅ بناء تطبيقات Flask
- ✅ تطوير واجهات ويب حديثة

---

## 🤝 المساهمة

يمكنك تطوير المشروع بإضافة:
- 🔐 نظام مصادقة حقيقي
- 💾 قاعدة بيانات
- 📊 لوحة تحكم للإحصائيات
- 🔄 خوارزميات أخرى (Least Connections, IP Hash)
- 🛡️ SSL/TLS
- 📈 Monitoring متقدم

---

## 📄 الترخيص

هذا المشروع مفتوح المصدر ومتاح للاستخدام التعليمي.

---

## 🔗 روابط مفيدة

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Load Balancing Algorithms](https://www.nginx.com/blog/choosing-nginx-plus-load-balancing-techniques/)
- [Weighted Round Robin](https://en.wikipedia.org/wiki/Weighted_round_robin)

---

<div align="center">

### ✨ تم التطوير بـ ❤️ لمادة الحوسبة السحابية

**Made with Python • Flask • Docker**

</div>

---

## 📝 Overview (English)

An educational project demonstrating how to build a Load Balancer using the **Weighted Round Robin** algorithm with a modern login page and three virtual servers using Docker.

### Features

- Modern login page with Dark Mode and Glassmorphism
- Smart load balancer with Weighted Round Robin algorithm
- Three Flask servers in separate Docker containers
- Test script to send 100 requests and analyze distribution
- Real-time statistics monitoring
- Full Arabic language support (RTL)

### Quick Start

```bash
# Install dependencies
pip install -r server/requirements.txt
pip install -r requirements.txt

# Start Docker servers
docker-compose up -d --build

# Start load balancer (new terminal)
python load_balancer.py

# Run test client (new terminal)
python client.py
```

### Technologies

- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python 3.9, Flask 3.0.0
- **Containerization**: Docker, Docker Compose
- **Load Balancing**: Custom Weighted Round Robin
- **Design**: Modern UI with Glassmorphism

---

<div align="center">

**⭐ If you find this project helpful, please give it a star!**

</div>
